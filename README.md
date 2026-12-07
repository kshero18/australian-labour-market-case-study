# Australian Labour Market Case Study

This project explores whether finding professional work is genuinely becoming harder for graduates in Australia, with a particular focus on South Australia.

The analysis combines graduate employment outcomes, broader labour-market indicators, occupational employment trends and industry-level data. It gives a university careers team evidence to discuss study areas, occupations, industries and locations with graduates.

**[Download the Power BI report](dashboard.pbix)** · [Check the figures against the source snapshots](docs/dashboard-measure-checks.md) · [Read the findings](docs/findings.md) · [View the data source register](docs/data_source_register.md)

## Tools

- Python (pandas) — data cleaning and exploratory analysis
- Power BI — dashboard development and DAX measures
- Git & GitHub — version control and project documentation
- GitHub Projects — Agile/Scrum task and sprint management

## Processed Data

The dashboard uses the following processed datasets:

- `labour_force_aus_sa_2021_2026.csv` – ABS Labour Force indicators for Australia and South Australia
- `qilt_undergraduate_employment_by_study_area_2024_2025.csv` – QILT undergraduate employment outcomes by study area
- `nero_selected_occupations_2021_2026.csv` – JSA NERO employment estimates for selected ICT and healthcare occupations
- `abs_industry_2021_2026.csv` – ABS industry-level main jobs and job vacancies

`nero_ict_2021_2026.csv` is an earlier ICT-only processed dataset and has been superseded by `nero_selected_occupations_2021_2026.csv`.

## Business Problem

This case study was conducted for a university employability or careers team as the stakeholder. General labour-market indicators do not always provide a deeper view of the employment conditions graduates may face across different fields, occupations and regions. The analysis was conducted to help the team better advise students using clear, evidence-based insights and dashboards.

## Business Questions

The analysis focuses on the following questions:

1. How do graduate employment outcomes differ across fields of study?
2. Which selected occupations are growing or declining across Adelaide?
3. Which South Australian industries are growing, and where are current job vacancies concentrated?
4. How do South Australian labour-market conditions compare with Australia overall?
5. Do a graduate's target field, occupation and location align with stronger or weaker labour-market conditions?

## Data Sources

The case study combines multiple Australian labour-market datasets:

- **ABS Labour Force** — unemployment, participation and employment-to-population indicators for South Australia and Australia.
- **QILT Graduate Outcomes Survey (GOS)** — graduate employment outcomes across fields of study.
- **Jobs and Skills Australia NERO** — regional employment estimates for selected occupations across Adelaide.
- **ABS Labour Account** — employment and job vacancies across South Australian industries.

Detailed information about the datasets, measures and limitations is available in `docs/data_source_register.md`.

## Methodology

The case study followed a combined business analysis and data analysis approach:

1. **Problem definition and stakeholder analysis** — Defined the university employability team as the stakeholder and identified the business questions the analysis needed to answer.
2. **Literature and data review** — Reviewed labour-market and graduate-employment sources to understand the broader context and identify suitable datasets.
3. **Data preparation** — Inspected, cleaned and transformed ABS, QILT and JSA datasets using Python, keeping raw and processed data separate for reproducibility.
4. **Exploratory analysis** — Analysed labour-market conditions across time, graduate fields of study, selected occupations, industries and geographic areas.
5. **Cross-source analysis** — Compared findings across datasets rather than relying on a single labour-market indicator.
6. **Dashboard development** — Built a three-page Power BI dashboard covering overall labour-market conditions, graduate and occupation insights, and industry opportunities.
7. **Recommendations** — Translated the findings into practical recommendations for a university employability team.

## Key Findings

- South Australia had a slightly lower unemployment rate than Australia overall, but also lower participation and employment-to-population rates. This shows that unemployment alone does not provide a complete picture of labour-market conditions.
- Graduate employment outcomes varied considerably across fields of study. In 2025, undergraduate full-time employment ranged from around 53% in Creative Arts to over 90% in several health-related fields.
- Graduate outcomes also changed differently between 2024 and 2025. While overall full-time employment improved, some fields including Computing and Information Systems declined.
- Employment trends differed even between related occupations. Within the selected ICT occupations in Adelaide, some occupations recorded growth while others declined.
- Most South Australian industries recorded employment growth between 2021 and 2026, but industry size, historical growth and current job vacancies showed different patterns.
- Overall, the evidence suggests that graduate employment conditions are better understood through a combination of field, occupation, industry, location and broader labour-market indicators rather than a single headline measure.

The dashboard measure checks record each source's period, the absolute and percentage-point changes, and the number of matched Adelaide regions behind each occupational estimate. Rebuild them from the committed CSVs with `python -m pip install pandas` followed by `python scripts/verify_dashboard.py`.

## Dashboard

The Power BI dashboard is organised into three pages:

### 1. Labour Market Overview

Compares South Australia with Australia using unemployment, participation and employment-to-population indicators over time.

![Labour Market Overview](images/labour-market-overview.png)

### 2. Graduate & Occupation Insights

Explores graduate full-time employment across fields of study, changes in graduate outcomes between 2024 and 2025, and recent employment trends across selected Adelaide occupations.

![Graduate and Occupation Insights](images/graduate-occupation-insights.png)

### 3. Industry Opportunities

Examines South Australian industries from three different perspectives: current employment size, current job vacancies and employment growth between 2021 and 2026.

![Industry Opportunities](images/industry-opportunities.png)

## Stakeholder Recommendations

Based on the analysis, a university employability team could:

- Provide career guidance at the occupation level rather than relying only on broad fields of study, helping graduates identify where their skills may be relevant across different industries.
- Use multiple labour-market indicators when advising students rather than relying only on headline unemployment rates.
- Explore geographic differences when advising graduates who are open to relocation.
- Distinguish between historical employment growth and current vacancy demand when discussing employment opportunities.

## Limitations

- The datasets measure different aspects of the labour market and should not be interpreted as directly equivalent.
- Graduate outcomes by field of study do not directly represent demand for specific occupations.
- NERO estimates were used to understand the direction and scale of occupational employment changes rather than as precise employment counts.
- The analysis does not include individual factors such as application behaviour, work experience, visa conditions, networking or employer selection processes.
- The findings therefore provide market-level context and cannot explain why an individual graduate does or does not receive interviews or job offers.

