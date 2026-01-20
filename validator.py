import json
from jsonschema import Draft7Validator
import great_expectations as ge  # library included as required
import pandas as pd

def validate_schema(df, schema_path):
    with open(schema_path) as f:
        schema = json.load(f)

    validator = Draft7Validator(schema)
    errors = []

    for i, row in df.iterrows():
        for err in validator.iter_errors(row.to_dict()):
            errors.append(f"Row {i}: {err.message}")

    return errors

def validate_quality(df):
    errors = []

    if "email" in df.columns:
        invalid_emails = df[df["email"].isnull()]
        for idx in invalid_emails.index:
            errors.append(f"Row {idx}: Email is null")

    return errors



