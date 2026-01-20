from data_quality.loader import load_csv
from data_quality.standardizer import standardize_data
from data_quality.validator import validate_schema, validate_quality
from data_quality.reporter import generate_report

def run_pipeline():
    df = load_csv("data/raw_data.csv")
    df = standardize_data(df)

    schema_errors = validate_schema(df, "config/schema.json")
    ge_result = validate_quality(df)

    generate_report(schema_errors, ge_result, "reports/data_quality_report.html")

