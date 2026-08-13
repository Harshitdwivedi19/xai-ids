import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.preprocessing import LabelEncoder, MinMaxScaler
from sklearn.model_selection import train_test_split

DROP_COLUMNS = [
    "frame.time",
    "ip.src_host",
    "ip.dst_host",
    "arp.src.proto_ipv4",
    "arp.dst.proto_ipv4",
    "http.file_data",
    "http.request.full_uri",
    "http.request.uri.query",
    "tcp.options",
    "tcp.payload",
    "mqtt.msg"
]

def load_and_preprocess_ml(csv_path, test_size=0.2, random_state=42):
    """
    Load and preprocess the ML-EdgeIIoT dataset.
    """
    print(f"Loading ML dataset from {csv_path}...")
    df = pd.read_csv(csv_path, low_memory=False)
    
    print(f"Initial shape: {df.shape}")
    
    # Drop duplicates & missing values
    df = df.drop_duplicates().dropna()
    print(f"Shape after dropping duplicates & NaN: {df.shape}")
    
    # Drop unnecessary columns
    df = df.drop(columns=DROP_COLUMNS, errors="ignore")
    
    # Separate features and target
    X = df.drop(columns=["Attack_type"])
    y = df["Attack_type"]
    
    if "Attack_label" in X.columns:
        X = X.drop(columns=["Attack_label"])
    
    feature_names = list(X.columns)
    
    # Categorical encoding
    categorical_cols = X.select_dtypes(include=["object"]).columns
    encoders = {}
    for col in categorical_cols:
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col].astype(str))
        encoders[col] = le
        
    # Encode target
    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(y)
    class_names = list(label_encoder.classes_)
    
    # Handle infinite values & NaNs
    X = X.replace([np.inf, -np.inf], np.nan).fillna(0)
    
    # Scaling
    scaler = MinMaxScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y_encoded, test_size=test_size, random_state=random_state, stratify=y_encoded
    )
    
    return {
        "X_train": X_train,
        "X_test": X_test,
        "y_train": y_train,
        "y_test": y_test,
        "feature_names": feature_names,
        "class_names": class_names,
        "scaler": scaler,
        "label_encoder": label_encoder,
        "encoders": encoders,
        "raw_X": X
    }
