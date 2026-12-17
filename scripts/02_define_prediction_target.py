from pathlib import Path
import pandas as pd

# Locate the project and data folders
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

# Load the shipment and scan records
shipments = pd.read_csv(DATA_DIR / "Shipments.csv")
scan_events = pd.read_csv(DATA_DIR / "Scan_Events.csv")

print("Shipments:", shipments.shape)
print("Scan events:", scan_events.shape)

print("\nShipment date columns:")
print(shipments[["Promised_Delivery_Date", "Delivery_DateTime"]].head(10))

print("\nDelivery status counts:")
print(shipments["Delivery_Status"].value_counts(dropna=False))