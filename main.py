from src.config import DATASET_PATH
from src.data_loader import load_dataset

df = load_dataset(DATASET_PATH)

if df is not None:
    print(df.head())