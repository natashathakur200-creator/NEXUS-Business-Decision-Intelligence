from pathlib import Path
import io
import pandas as pd


def load_uploaded_dataset(uploaded_file):
    filename = uploaded_file.name.lower()

    if filename.endswith(".csv"):
        raw = uploaded_file.getvalue()

        for encoding in ["utf-8-sig", "cp1252", "latin1"]:
            try:
                return pd.read_csv(
                    io.BytesIO(raw),
                    encoding=encoding,
                    low_memory=False
                )
            except UnicodeDecodeError:
                continue

        raise ValueError("Unable to decode the uploaded CSV file.")

    if filename.endswith((".xlsx", ".xls")):
        return pd.read_excel(uploaded_file)

    raise ValueError("Unsupported file format. Upload CSV or Excel.")


def load_local_dataset(file_path, encoding=None):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    if path.suffix.lower() == ".csv":
        if encoding:
            return pd.read_csv(
                path,
                encoding=encoding,
                low_memory=False
            )

        for candidate in ["utf-8-sig", "cp1252", "latin1"]:
            try:
                return pd.read_csv(
                    path,
                    encoding=candidate,
                    low_memory=False
                )
            except UnicodeDecodeError:
                continue

        raise ValueError("Unable to decode the local CSV file.")

    if path.suffix.lower() in [".xlsx", ".xls"]:
        return pd.read_excel(path)

    raise ValueError("Unsupported dataset format.")
