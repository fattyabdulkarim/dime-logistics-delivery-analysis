
from pathlib import Path
import pandas as pd

# Project data folder
DATA_DIR = Path("data")

# Load the main shipments dataset
shipments = pd.read_csv(DATA_DIR / "Shipments.csv")

# Display basic information
print("SHIPMENTS DATASET")
print("-" * 40)

print("Shape:", shipments.shape)

print("\nColumn names:")
print(shipments.columns.tolist())

print("\nFirst five rows:")
print(shipments.head())

print("\nData types:")
print(shipments.dtypes)

print("\nMissing values:")
print(shipments.isnull().sum())

print("\nTotal rows:", len(shipments))
print("Total columns:", len(shipments.columns))
print("Duplicate rows:", shipments.duplicated().sum())

print("\nLIBRARY CHECK")
print("Pandas:", pd.__version__)

import numpy as np
import matplotlib
import seaborn as sns
import sklearn

print("NumPy:", np.__version__)
print("Matplotlib:", matplotlib.__version__)
print("Seaborn:", sns.__version__)
print("Scikit-learn:", sklearn.__version__)