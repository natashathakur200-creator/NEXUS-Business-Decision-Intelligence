from pathlib import Path
import pandas as pd


def export_analysis_to_excel(results, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        for name, value in results.items():
            if isinstance(value, pd.DataFrame):
                value.to_excel(
                    writer,
                    sheet_name=name[:31],
                    index=False
                )

            elif isinstance(value, dict):
                pd.DataFrame([value]).to_excel(
                    writer,
                    sheet_name=name[:31],
                    index=False
                )

            elif isinstance(value, list) and value:
                pd.DataFrame(value).to_excel(
                    writer,
                    sheet_name=name[:31],
                    index=False
                )

    return str(output_path)


def export_dataframe_to_csv(df, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    return str(output_path)
