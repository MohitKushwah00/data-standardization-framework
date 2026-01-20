def generate_report(schema_errors, ge_result, output):
    with open(output, "w") as f:
        f.write("<h1>Data Quality Report</h1>")

        f.write("<h2>Schema Errors</h2>")
        if schema_errors:
            for e in schema_errors:
                f.write(f"<p>{e}</p>")
        else:
            f.write("<p>No schema errors</p>")

        f.write("<h2>Great Expectations</h2>")
        f.write(str(ge_result))

