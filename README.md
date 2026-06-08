# Pima Indians Diabetes Dashboard

A professional data visualization dashboard built for the Exploratory Data Analysis course.

## Setup & Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Project Structure
```
dashboard_project/
├── data/
│   └── pima-indians-diabetes_data.txt
├── app.py          — Main Streamlit dashboard
├── charts.py       — All 10 chart functions
├── filters.py      — Data loading, cleaning & filtering
├── requirements.txt
└── README.md
```

## Key Insights
- 34.9% of patients are diabetic (268/768)
- Diabetic patients have significantly higher average glucose (~140 vs ~110 mg/dL)
- Higher BMI correlates strongly with diabetes
- Glucose and BMI are the strongest predictors of diabetes outcome
- Older age groups show higher diabetic prevalence

## Charts Included
1. Pie Chart — Outcome distribution
2. Histogram — Any feature (selectable)
3. Line Chart — Avg glucose by age group
4. Bar Chart — Avg BMI by outcome
5. Scatter Plot — Glucose vs BMI
6. Box Plot — Multi-feature spread
7. Heatmap — Feature correlations
8. Area Chart — Cumulative pregnancies
9. Count Plot — Pregnancy frequency
10. Violin Plot — Age density by outcome

## Filters
- Diabetes Status (multi-select)
- Age range slider
- Glucose range slider
- BMI range slider
- Text/keyword search
- Reset all filters button

## Course
Exploratory Data Analysis — Instructor: Ali Hassan Sherazi
Submission: 05-June-2026
