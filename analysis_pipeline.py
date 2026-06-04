"""
Amazon Supply Chain Integration Data Analysis Project

What this script does:
1. Connects to MySQL.
2. Reads the analysis view vw_analysis_dataset.
3. Runs descriptive statistics.
4. Runs correlation analysis.
5. Runs two multiple linear regression models:
   - Operational Efficiency model
   - Customer Satisfaction model
6. Runs ANOVA to compare dependent variables by supplier group.
7. Saves outputs into /outputs.

Install:
    pip install pandas sqlalchemy pymysql statsmodels matplotlib scipy openpyxl

Run:
    python analysis_pipeline.py

Before running:
    Update DB_USER, DB_PASSWORD, DB_HOST, DB_NAME below.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine
import statsmodels.api as sm
import statsmodels.formula.api as smf

DB_USER = "root"
DB_PASSWORD = "your_password"
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "amazon_supply_chain_analytics"

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

FEATURES = [
    "vertical_integration",
    "technology_adoption",
    "supplier_collaboration",
    "inventory_management",
    "logistics_optimization",
    "global_sourcing_strategy",
    "transportation_disruptions",
    "high_freight_costs",
    "last_mile_delivery_demand",
]

DEPENDENT_VARS = ["operational_efficiency", "customer_satisfaction"]


def get_engine():
    connection_url = (
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )
    return create_engine(connection_url)


def load_data(engine):
    query = "SELECT * FROM vw_analysis_dataset;"
    df = pd.read_sql(query, engine)
    return df


def descriptive_analysis(df):
    desc = df[FEATURES + DEPENDENT_VARS].describe().T
    desc.to_csv(OUTPUT_DIR / "descriptive_statistics.csv")
    print("\nDescriptive Statistics")
    print(desc)


def correlation_analysis(df):
    corr = df[FEATURES + DEPENDENT_VARS].corr()
    corr.to_csv(OUTPUT_DIR / "correlation_matrix.csv")
    print("\nCorrelation Matrix")
    print(corr)

    # Simple heatmap without specifying colors/styles
    plt.figure(figsize=(12, 8))
    plt.imshow(corr, aspect="auto")
    plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
    plt.yticks(range(len(corr.index)), corr.index)
    plt.colorbar()
    plt.title("Correlation Matrix")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "correlation_matrix.png")
    plt.close()


def regression_model(df, dependent_var):
    X = df[FEATURES]
    y = df[dependent_var]

    X = sm.add_constant(X)
    model = sm.OLS(y, X).fit()

    summary_text = model.summary().as_text()
    with open(OUTPUT_DIR / f"regression_{dependent_var}.txt", "w", encoding="utf-8") as f:
        f.write(summary_text)

    results = pd.DataFrame({
        "variable": model.params.index,
        "coefficient": model.params.values,
        "p_value": model.pvalues.values,
        "significant_at_0_05": model.pvalues.values < 0.05
    })
    results.to_csv(OUTPUT_DIR / f"regression_{dependent_var}_coefficients.csv", index=False)

    print(f"\nRegression Model: {dependent_var}")
    print(results)
    print(f"R-squared: {model.rsquared:.3f}")

    return model, results


def anova_analysis(df, dependent_var, group_var):
    formula = f"{dependent_var} ~ C({group_var})"
    model = smf.ols(formula, data=df).fit()
    anova_table = sm.stats.anova_lm(model, typ=2)
    anova_table.to_csv(OUTPUT_DIR / f"anova_{dependent_var}_by_{group_var}.csv")

    print(f"\nANOVA: {dependent_var} by {group_var}")
    print(anova_table)


def main():
    engine = get_engine()
    df = load_data(engine)

    print(f"Loaded {len(df)} survey responses.")

    descriptive_analysis(df)
    correlation_analysis(df)

    for dv in DEPENDENT_VARS:
        regression_model(df, dv)

    for dv in DEPENDENT_VARS:
        anova_analysis(df, dv, "supplier_type")
        anova_analysis(df, dv, "region")
        anova_analysis(df, dv, "company_size")

    print("\nAnalysis complete. Check the outputs folder.")


if __name__ == "__main__":
    main()
