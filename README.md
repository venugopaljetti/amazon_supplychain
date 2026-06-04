# Amazon Supply Chain Integration Data Analysis Project

## Project Title
Analysing the Impact of Supply Chain Integration Strategies on Operational Efficiency and Customer Satisfaction in Amazon Inc.

## Business Objective
The project converts the dissertation into a practical data analysis workflow. It uses supplier survey data to identify which supply chain integration strategies have the strongest effect on:
- Operational efficiency
- Customer satisfaction

## Dataset
The original dissertation design used quantitative survey data collected from 125 Amazon suppliers through Google Forms. This package includes synthetic demo data so you can show the project in an interview. Replace it with your real survey export when available.

## Main Variables

### Independent Variables
- vertical_integration
- technology_adoption
- supplier_collaboration
- inventory_management
- logistics_optimization
- global_sourcing_strategy
- transportation_disruptions
- high_freight_costs
- last_mile_delivery_demand

### Dependent Variables
- operational_efficiency
- customer_satisfaction

## Files Included
- `01_schema.sql` — creates MySQL database, tables, and analysis view.
- `02_seed_sample_data.sql` — inserts 125 synthetic demo records.
- `analysis_pipeline.py` — Python script for descriptive analysis, correlation, regression, and ANOVA.
- `requirements.txt` — Python dependencies.
- `interview_explanation.md` — explanation you can use in interviews.

## How to Run

### 1. Create the database
```bash
mysql -u root -p < 01_schema.sql
```

### 2. Insert sample data
```bash
mysql -u root -p < 02_seed_sample_data.sql
```

### 3. Install Python packages
```bash
pip install -r requirements.txt
```

### 4. Update database credentials
Open `analysis_pipeline.py` and update:
```python
DB_USER = "root"
DB_PASSWORD = "your_password"
```

### 5. Run analysis
```bash
python analysis_pipeline.py
```

## Outputs
The Python script creates an `outputs` folder containing:
- descriptive_statistics.csv
- correlation_matrix.csv
- correlation_matrix.png
- regression_operational_efficiency.txt
- regression_customer_satisfaction.txt
- ANOVA CSV files
