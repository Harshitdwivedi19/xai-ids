import pandas as pd


def load_dataset(path):
    """
    Load the Edge-IIoT dataset.

    Parameters
    ----------
    path : str
        Path to CSV file.

    Returns
    -------
    pd.DataFrame
    """
    try:
        df = pd.read_csv(path, low_memory=False)
        print("=" * 60)
        print("Dataset loaded successfully.")
        print("=" * 60)
        return df

    except Exception as e:
        print(f"Error loading dataset: {e}")
        return None