import kagglehub
import pandas as pd
from pathlib import Path
import zipfile

def load_superstore_data() -> pd.DataFrame:
    dataset_path = Path(
        kagglehub.dataset_download("vivek468/superstore-dataset-final")
    )

    csv_files = list(dataset_path.glob("*.csv"))

    if not csv_files:
        zip_files = list(dataset_path.glob("*.zip"))
        if not zip_files:
            raise FileNotFoundError("No CSV or ZIP file found")

        with zipfile.ZipFile(zip_files[0], "r") as zip_ref:
            zip_ref.extractall(dataset_path)

        csv_files = list(dataset_path.glob("*.csv"))

    csv_path = csv_files[0]

    df = pd.read_csv(csv_path, encoding="ISO-8859-1")

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("\ufeff", "", regex=False)
    )

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["ship_date"] = pd.to_datetime(df["ship_date"], errors="coerce")

    return df