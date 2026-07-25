# 🏥 Healthcare Operations Analytics Dashboard

> **An end-to-end healthcare analytics project built with Python and Power BI to simulate hospital operations, monitor key performance indicators, and deliver executive-level business insights through interactive dashboards.**

<p align="center">

![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-Data%20Generation-3776AB?logo=python&logoColor=white)
![DAX](https://img.shields.io/badge/DAX-Analytics-blue)
![SQL Ready](https://img.shields.io/badge/SQL-Star%20Schema-success)
![Status](https://img.shields.io/badge/Project-Complete-brightgreen)

</p>

---

## Executive Summary

Healthcare organizations generate enormous amounts of operational data every day. Transforming that data into meaningful insights is essential for improving patient outcomes, reducing operational costs, and supporting informed executive decision-making.

This project demonstrates a complete analytics workflow by simulating hospital encounter data, designing a dimensional data model, developing advanced DAX calculations, and building an interactive Power BI dashboard for healthcare leaders.

Rather than focusing solely on visualization, the project emphasizes the full analytics lifecycle—from data generation and modeling to business intelligence and storytelling.

---

## Key Features

- 📊 Interactive three-page Power BI dashboard
- 🐍 Python-generated synthetic healthcare dataset (5,000 records)
- ⭐ Star schema data model
- 📈 Executive KPI reporting with DAX
- 🎯 Conditional formatting and business-rule driven metrics
- 📅 Time-series operational trend analysis

---

# Dashboard Preview

## Executive Dashboard

![Executive Dashboard](screenshots/executive-dashboard.png)

A high-level view of hospital performance, featuring executive KPIs, operational trends, department comparisons, and overall hospital status.

---

## Department Performance

![Department Performance](screenshots/department-performance.png)

Department-level performance metrics highlighting wait times, patient satisfaction, treatment costs, and operational efficiency across clinical departments.

---

## Operational Trends & Quality

![Operational Trends](screenshots/operational-trends.png)

Time-series analysis of admissions, treatment costs, patient satisfaction, and readmission rates for identifying long-term operational trends.

---

## Data Model

![Data Model](screenshots/data-model.png)

A star schema designed to support efficient reporting, scalable analytics, and reusable business measures.

---

# Project Highlights

- Generated 5,000 realistic hospital encounters with Python
- Designed a dimensional star schema for reporting
- Built reusable DAX measures for executive KPIs
- Developed a three-page interactive Power BI dashboard
- Implemented business-rule-driven conditional formatting
- Created a portfolio-ready healthcare analytics solution

---

# Business Challenge

Hospital executives monitor dozens of performance indicators simultaneously.

Without a centralized reporting solution, answering questions such as:

- Which departments have the longest patient wait times?
- Which providers consistently deliver higher patient satisfaction?
- Are readmission rates improving?
- How are treatment costs changing over time?
- Which departments require operational attention?

often requires pulling information from multiple systems.

This project demonstrates how business intelligence tools can consolidate operational data into a single executive dashboard that supports faster, data-driven decision making.

---

# Business Objectives

The dashboard was designed to help healthcare leadership:

- Monitor hospital performance at a glance
- Identify operational bottlenecks
- Compare department performance
- Track patient satisfaction trends
- Analyze treatment costs
- Measure readmission performance
- Explore historical trends through interactive filtering

---

# Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Synthetic healthcare data generation |
| Power BI Desktop | Dashboard development |
| Power Query | Data transformation |
| DAX | Business calculations |
| Star Schema | Dimensional data modeling |
| Git & GitHub | Version control and portfolio presentation |

---

# Repository Structure

```text
healthcare-operations-analytics-dashboard/

│
├── data/
│   ├── cleaned/
│   └── raw/
│       └── hospital_encounters.csv
│
├── powerbi/
│   └── Healthcare_Analytics_Portfolio.pbix
│
├── python/
│   ├── generate_dataset.py
│   ├── analyze_dataset.py
│   └── validation_script.py
│
├── screenshots/
│   ├── executive-dashboard.png
│   ├── department-performance.png
│   ├── operational-trends.png
│   └── data-model.png
│
├── README.md
├── LICENSE
├── requirements.txt
└── .gitignore
```

---

# Dataset Overview

Because real healthcare data is protected under HIPAA and other privacy regulations, this project uses a fully synthetic dataset generated with Python.

The generator creates realistic hospital encounters while preserving plausible relationships between operational variables.

Each record represents an individual patient encounter.

### Dataset Includes

- Admission Date
- Discharge Date
- Department
- Provider
- Age
- Age Group
- Gender
- Insurance Type
- Wait Time
- Length of Stay
- Treatment Cost
- Satisfaction Score
- 30-Day Readmission Indicator

The generator incorporates department-specific business rules to create realistic variation between Emergency, Cardiology, Oncology, Pediatrics, Neurology, Orthopedics, and General Medicine.

---

# Data Model

The project follows a dimensional Star Schema designed for analytical reporting.

## Fact Table

**Hospital Encounters**

Contains all measurable operational metrics.

Examples:

- Wait Time
- Treatment Cost
- Satisfaction Score
- Readmission Status
- Length of Stay

## Dimension Tables

- Date
- Department
- Provider
- Insurance
- Patient Demographics

Separating dimensions from facts improves report performance, simplifies DAX calculations, and follows industry-standard data warehousing practices.

---

# Dashboard Walkthrough

## 1. Executive Dashboard

The Executive Dashboard provides hospital leadership with a real-time snapshot of organizational performance. Designed for rapid decision-making, it consolidates critical operational metrics into a single view while allowing users to drill deeper through interactive filtering.

### Key Performance Indicators

- **Total Patients**
  - Total number of patient encounters within the selected time period.

- **Average Wait Time**
  - Average time patients waited before receiving care.

- **Average Satisfaction Score**
  - Mean patient satisfaction rating on a 10-point scale.

- **Average Length of Stay**
  - Average number of days patients remained admitted.

- **Total Treatment Cost**
  - Aggregate cost of all treatments during the selected period.

- **30-Day Readmission Rate**
  - Percentage of patients readmitted within 30 days of discharge.

### Executive Features

- Dynamic KPI cards
- Interactive slicers
- Department comparisons
- Automatic conditional formatting
- Hospital Status Score
- Executive Summary narrative

The dashboard was intentionally designed with a clean layout that prioritizes readability and enables executives to identify operational issues within seconds.

---

# 2. Department Performance

While the Executive Dashboard provides an organization-wide overview, the Department Performance page enables detailed operational analysis.

Managers can compare departments using standardized KPIs to identify strengths, opportunities for improvement, and resource allocation priorities.

### Included Visualizations

- Average Wait Time by Department
- Patient Satisfaction by Department
- Average Treatment Cost by Department
- Average Wait Time by Provider
- Patient Volume by Department

Department-specific targets are incorporated into the visuals, allowing users to quickly identify areas performing above or below operational expectations.

Conditional formatting highlights exceptional performance while drawing attention to departments requiring further review.

---

# 3. Operational Trends & Quality

Healthcare performance changes over time. Trend analysis is essential for distinguishing temporary fluctuations from long-term operational patterns.

This page focuses on historical analysis and quality metrics.

### Included Visualizations

- Monthly Admissions
- Monthly Treatment Costs
- Average Wait Time Trends
- Satisfaction Trends
- Readmission Rate Trends

A dynamic date slicer allows users to focus on specific reporting periods while maintaining consistent calculations throughout the report.

Rather than viewing metrics as isolated snapshots, executives can evaluate whether operational performance is improving, remaining stable, or declining over time.

---

# Data Generation

One of the primary goals of this project was to demonstrate Python as part of an analytics workflow rather than relying on an existing dataset.

The synthetic data generator creates realistic hospital encounters using configurable business rules.

### Generator Features

- Reproducible random seed
- Department-specific patient distributions
- Provider assignments by department
- Realistic wait time ranges
- Variable treatment costs
- Insurance distributions
- Length-of-stay calculations
- Satisfaction scoring
- Readmission probability modeling
- Admission and discharge dates

Although the dataset is fictional, the relationships between variables were designed to resemble realistic operational behavior, allowing meaningful analysis while avoiding the use of protected healthcare information.

---

# DAX Highlights

Power BI's analytical capabilities are driven by reusable DAX measures that calculate KPIs dynamically based on report filters.

Examples include:

### Total Patients

```DAX
Total Patients =
COUNTROWS('Hospital Encounters')
```

### Average Wait Time

```DAX
Average Wait Time =
AVERAGE('Hospital Encounters'[WaitTimeMinutes])
```

### Average Satisfaction

```DAX
Average Satisfaction =
AVERAGE('Hospital Encounters'[SatisfactionScore])
```

### Readmission Rate

```DAX
Readmission Rate =
DIVIDE(
    [Readmitted Patients],
    [Total Patients],
    0
)
```

Additional measures support:

- Executive KPI cards
- Conditional formatting
- Hospital Status Score
- Dynamic executive summaries
- Department comparisons
- Trend analysis

Building reusable measures reduced report complexity while ensuring consistent calculations across every dashboard page.

---

# Business Insights

This dashboard demonstrates how business intelligence can support operational decision-making within healthcare organizations.

Examples of questions the report can answer include:

- Which departments consistently exceed target wait times?
- Which providers deliver the highest patient satisfaction?
- How do treatment costs vary by department?
- Which departments experience the highest readmission rates?
- Are operational improvements producing measurable results over time?
- Which metrics require immediate executive attention?

Rather than presenting isolated statistics, the dashboard encourages users to investigate relationships between operational efficiency, patient experience, and financial performance.

---

# Technical Skills Demonstrated

This project showcases experience with:

### Data Analytics

- KPI Development
- Business Intelligence
- Data Storytelling
- Trend Analysis
- Executive Reporting

### Power BI

- Data Modeling
- Power Query
- Interactive Reports
- Drill-through Navigation
- Conditional Formatting
- Bookmarks and Slicers
- DAX Measures

### Python

- Synthetic Data Generation
- Data Validation
- Business Rule Simulation
- Randomized Data Modeling

### Professional Practices

- Git Version Control
- Repository Documentation
- Project Organization
- Reproducible Analytics Workflow

---

# Installation

## Prerequisites

To explore or modify this project, you'll need:

- Power BI Desktop
- Python 3.11 or later
- Git (optional, for cloning the repository)

---

## Clone the Repository

```bash
git clone https://github.com/CombatCamera/Healthcare-Analytics-Portfolio.git

cd Healthcare-Analytics-Portfolio/healthcare-operations-analytics-dashboard
```

---

## Install Python Dependencies

It is recommended to use a virtual environment before installing dependencies.

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

---

## Generate the Dataset

If you'd like to create a fresh dataset, run:

```bash
python python/generate_dataset.py
```

This will generate a new `hospital_encounters.csv` file in the `data` folder using the project's configurable business rules.

---

## Open the Dashboard

1. Launch **Power BI Desktop**
2. Open:

```text
powerbi/Healthcare_Analytics_Portfolio.pbix
```

3. If prompted, refresh the data model.

The dashboard is fully interactive and supports filtering by department, provider, insurance type, gender, age group, and reporting period.

---

# Project Outcomes

This project demonstrates the complete lifecycle of a modern analytics solution—from data creation to executive reporting.

### Data Engineering

- Designed a realistic synthetic healthcare dataset
- Applied business rules to model operational behavior
- Validated generated data for consistency and quality

### Data Modeling

- Built a dimensional star schema
- Established relationships for efficient querying
- Structured the model for scalable reporting

### Analytics

- Created reusable DAX measures
- Calculated executive KPIs
- Developed dynamic business metrics
- Applied conditional formatting based on performance thresholds

### Visualization

- Designed a three-page interactive dashboard
- Balanced executive summaries with detailed operational analysis
- Focused on clarity, accessibility, and actionable insights

---

# Future Enhancements

Potential future improvements include:

- SQL Server or Azure SQL integration
- Automated data refresh with Power BI Service
- Row-level security for user-specific dashboards
- Forecasting and anomaly detection using Power BI AI features
- Integration with real-time operational data feeds

---

# Project Summary

This portfolio project demonstrates a complete healthcare analytics workflow by combining synthetic data generation, dimensional modeling, and executive reporting.

Key achievements include:

- Generating a realistic synthetic hospital encounter dataset with Python
- Designing a star schema for scalable reporting
- Building a Power BI dashboard with executive KPIs, departmental analysis, and trend tracking
- Validating the dataset and analytics pipeline with Python utilities
- Documenting the full solution for portfolio presentation

The repository is now ready for exploration, extension, and presentation as a polished healthcare analytics case study.

---

# Contributing

If you would like to help improve this project, see `CONTRIBUTING.md` for setup instructions, common tasks, and contribution guidelines.

- Row-level security (RLS)
- Forecasting using Power BI predictive analytics
- Additional drill-through pages
- Executive PDF reporting
- Department benchmarking against national averages
- Integration with publicly available healthcare datasets for comparative analysis
- Publish the dashboard to Power BI Service for secure web-based sharing and scheduled refreshes.

These enhancements would expand the project while maintaining the same architectural foundation.

---

# Lessons Learned

Building this project reinforced several important principles of analytics and business intelligence.

### Data quality drives everything

Even well-designed dashboards can produce misleading conclusions if the underlying data is inconsistent. Building the Python generator emphasized the importance of realistic distributions, validation, and repeatable processes.

### Business context matters

A dashboard should answer business questions—not simply display metrics. Every visualization in this project was chosen because it supports a decision that hospital leaders might need to make.

### Simplicity improves usability

Reducing unnecessary visual clutter, applying consistent formatting, and using a clean layout made the dashboard easier to interpret and more effective for executive audiences.

### Analytics is an end-to-end process

This project combines multiple disciplines:

- Data generation
- Data transformation
- Data modeling
- Analytical calculations
- Visualization
- Documentation

Seeing these components work together highlights how each stage contributes to delivering meaningful business insights.

---

# About the Author

I'm an aspiring Data Analyst with a passion for transforming raw data into meaningful, actionable insights.

This project was built to strengthen my skills in:

- Python
- Power BI
- Data Modeling
- DAX
- Business Intelligence
- Data Storytelling

My goal is to continue developing analytics solutions that combine strong technical foundations with clear communication and practical business value.

---

# Acknowledgments

This project was inspired by real-world healthcare operations and developed as a portfolio piece to demonstrate practical analytics skills.

No real patient information was used. All data was synthetically generated for educational and portfolio purposes.

---

# License

This project is licensed under the MIT License.

See the `LICENSE` file for additional details.

---

# Connect With Me

If you'd like to discuss this project, provide feedback, or connect professionally, feel free to reach out.

- **GitHub:** [CombatCamera](https://github.com/CombatCamera)

---

# Final Thoughts

This project demonstrates my ability to take an analytics solution from concept to completion—designing realistic data, building a scalable data model, developing reusable DAX calculations, and communicating actionable insights through interactive dashboards. It reflects the end-to-end analytical thinking, technical skills, and business focus that I aim to bring to a professional Data Analyst role.

Whether you're a recruiter, hiring manager, or fellow analyst, thank you for taking the time to explore this project. I hope it demonstrates not only technical proficiency, but also an understanding of how data can be transformed into insights that support better decisions.

---

⭐ **If you found this project interesting or useful, consider giving the repository a star.**