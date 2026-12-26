import os
import logging
import pandas as pd
import pyodbc
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# Find the main project folder automatically
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# CSV file location
CSV_PATH = os.path.join(
    PROJECT_DIR,
    "data",
    "processed",
    "telangana_crop_prices_cleaned.csv"
)

print("Project folder:", PROJECT_DIR)
print("CSV file:", CSV_PATH)
print("CSV exists:", os.path.exists(CSV_PATH))