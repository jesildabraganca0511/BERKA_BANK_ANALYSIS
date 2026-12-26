import pandas as pd
from pathlib import Path
from ..db_connection import engine
raw_dir=Path(__file__).resolve().parents[1] / "datasets"/ "raw"

for csv_path in raw_dir.glob("*.csv"):
    df = pd.read_csv(csv_path, sep=";", low_memory=True)
    df.to_sql(csv_path.stem, engine, if_exists="replace", index=False)