# City Pulse – Omnichannel Retail Analytics

A Python-based retail data engineering and analytics project using Pandas and NumPy to clean, transform and analyse retail transaction data to generate business insights.

## Problem Statement
Retail businesses generate large amounts of transaction data. Analysing raw data manually is difficult. This project uses Python to process retail data and identify sales trends, customer behaviour and product performance.

## Objectives
- Clean and preprocess raw retail data.
- Calculate important business KPIs.
- Analyse sales, products and customer segments.
- Identify business trends and patterns.
- Visualise insights using graphs.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib

## Project Structure
```text
City-Pulse-Omnichannel-Retail-Analytics/
├── README.md
├── setup.sh
├── requirement.txt
├── data/
│   ├── raw_data.csv
│   └── cleaned_data.csv
├── scripts/
│   ├── clean.py
│   └── analysis.py
└── outputs/
    └── graphs/
```

## Workflow
1. Load the raw retail dataset.
2. Clean missing values, duplicates and invalid records.
3. Transform and prepare the cleaned dataset.
4. Perform business analysis using Pandas.
5. Generate KPIs and visualisations.
6. Identify actionable business insights.

## Visualisations

The project includes six visualisations generated using Matplotlib:

1. City-wise Revenue
2. Revenue by Product Category
3. Monthly Revenue Trend
4. Order Status Distribution
5. Customer Segment Revenue
6. Delivery Days vs Customer Rating

### Graph Outputs

![City Revenue](c:\Users\Priya Darshini\Pictures\Screenshots\city wise revenue.png)




![Category Revenue](c:\Users\Priya Darshini\Pictures\Screenshots\revenue by product category.png)





![Monthly Revenue](c:\Users\Priya Darshini\Pictures\Screenshots\monthly revenue trend.png)





![Order Status](c:\Users\Priya Darshini\Pictures\Screenshots\order status distribution.png)





![Customer Segment](c:\Users\Priya Darshini\Pictures\Screenshots\revenue by customer segment.png)





![Delivery Rating](outputs/graphs/delivery_rating.png)

## How to Run

```bash
bash setup.sh
python scripts/clean.py
python scripts/analysis.py
```

## Expected Outputs
- Cleaned retail dataset.
- Business KPIs and analysis results.
- Six graphical visualisations.
- Business insights to support data-driven decisions.