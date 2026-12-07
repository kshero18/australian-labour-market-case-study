"""Rebuild the dashboard's checkable findings from the committed CSV snapshots."""

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
OUTPUT = ROOT / "docs" / "dashboard-measure-checks.md"
GEOGRAPHIES = ["South Australia", "Australia"]
ADELAIDE = ["Adelaide - Central and Hills", "Adelaide - North", "Adelaide - South", "Adelaide - West"]
RATES = {
    "unemployment_rate": "Unemployment",
    "participation_rate": "Participation",
    "employment_to_population_ratio": "Employment-to-population ratio",
}


def check_keys(frame, keys):
    if frame.empty or frame[keys].isna().any().any() or frame.duplicated(keys).any():
        raise ValueError(f"Expected one observation for each {', '.join(keys)}.")


def labour_force():
    frame = pd.read_csv(DATA / "labour_force_aus_sa_2021_2026.csv", parse_dates=["month"])
    frame = frame[frame["geography"].isin(GEOGRAPHIES)]
    check_keys(frame, ["month", "geography"])
    complete = frame.dropna(subset=list(RATES)).pivot(index="month", columns="geography", values=list(RATES))
    latest = complete.dropna().iloc[-1]
    lines = [f"### Seasonally adjusted labour force · {latest.name:%B %Y}",
             "", "| ABS metric | South Australia | Australia | SA minus Australia |", "| --- | ---: | ---: | ---: |"]
    for key, label in RATES.items():
        sa, australia = (latest[(key, geography)] for geography in GEOGRAPHIES)
        lines.append(f"| {label} | {sa:.2f}% | {australia:.2f}% | {sa-australia:+.2f} pp |")
    return lines


def graduates():
    frame = pd.read_csv(DATA / "qilt_undergraduate_employment_by_study_area_2024_2025.csv")
    check_keys(frame, ["study_area"])
    values = frame.set_index("study_area")[["full_time_employment_2024", "full_time_employment_2025"]]
    areas = values.drop("Total")
    ranked = areas.sort_values("full_time_employment_2025")
    selected = dict.fromkeys(["Total", "Computing and information systems", ranked.index[0], ranked.index[-1]])
    lines = ["### National undergraduate full-time employment · 2024 and 2025",
             "", "| QILT study area | 2024 | 2025 | Change |", "| --- | ---: | ---: | ---: |"]
    for name in selected:
        old, new = values.loc[name]
        lines.append(f"| {name} | {old:.1f}% | {new:.1f}% | {new-old:+.1f} pp |")
    return lines


def occupations():
    frame = pd.read_csv(DATA / "nero_selected_occupations_2021_2026.csv", parse_dates=["date"])
    adelaide = frame[frame["state_name"].eq("SA") & frame["sa4_name"].isin(ADELAIDE)].copy()
    adelaide["month"] = adelaide["date"].dt.to_period("M")
    keys = ["sa4_name", "anzsco4_code", "anzsco4_name"]
    check_keys(adelaide, [*keys, "month"])
    latest = adelaide["month"].max()
    prior = latest - 12
    matched = adelaide.pivot(index=keys, columns="month", values="nsc_emp")[[prior, latest]].dropna()
    matched = matched[matched[prior].gt(0)]
    changes = matched[latest].div(matched[prior]).sub(1).mul(100).rename("change_pct").reset_index()
    summary = changes.groupby("anzsco4_name")["change_pct"].agg(
        matched_regions="size", median_change="median", growing=lambda s: s.gt(0).sum()
    ).sort_values("median_change", ascending=False)
    lines = [
        f"### Adelaide occupation estimates · {prior.start_time:%B %Y} to {latest.start_time:%B %Y}", "",
        "| JSA NERO occupation | Matched SA4s | SA4s growing | Median change |",
        "| --- | ---: | ---: | ---: |",
    ]
    for name, row in summary.iterrows():
        lines.append(f"| {name} | {row.matched_regions:.0f} | {row.growing:.0f} | {row.median_change:+.1f}% |")
    lines += ["", "The median uses matched Adelaide SA4s with a positive starting estimate. NERO covers total occupational employment."]
    return lines


def industries():
    frame = pd.read_csv(DATA / "abs_industry_2021_2026.csv", parse_dates=["quarter"])
    industries = frame[frame["state"].eq("South Australia") & frame["industry"].ne("Total All Industries")].copy()
    industries["period"] = industries["quarter"].dt.to_period("Q")
    check_keys(industries, ["period", "industry"])
    first, last = industries["period"].min(), industries["period"].max()
    start = industries[industries["period"].eq(first)].set_index("industry")["main_jobs_000"]
    end = industries[industries["period"].eq(last)].set_index("industry")[["main_jobs_000", "job_vacancies_000"]]
    end = end.join(start.rename("starting_jobs"), how="inner")
    growth = end["main_jobs_000"].sub(end["starting_jobs"])
    first_quarter = f"{first.end_time:%B %Y}"
    last_quarter = f"{last.end_time:%B %Y}"
    lines = [
        f"### South Australian industries · {last_quarter} quarter", "",
        f"Main jobs rose in {int(growth.gt(0).sum())} of {len(end)} matched industries since the {first_quarter} quarter.", "",
        "| ABS Labour Account industry | Main jobs (000s) | Change since first quarter (000s) | Vacancies (000s) |",
        "| --- | ---: | ---: | ---: |",
    ]
    for name, row in end.nlargest(5, "job_vacancies_000").iterrows():
        lines.append(f"| {name} | {row.main_jobs_000:,.1f} | {growth[name]:+,.1f} | {row.job_vacancies_000:,.1f} |")
    return lines


def main():
    sections = [
        ["# Dashboard measure checks", "",
         "Generated from the committed data snapshots. Each table uses its own source period, geography and unit. "
         "Changes in rates are shown in percentage points (pp)."],
        labour_force(), graduates(), occupations(), industries(),
    ]
    OUTPUT.write_text("\n\n".join("\n".join(section) for section in sections) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
