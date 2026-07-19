"""
Configuration for data generation
"""

import os

# Base directories
BASE_DIR = os.path.join("data", "bronze")
OUTPUT_DIR = BASE_DIR

# Data volumes (can be adjusted for testing)
VOLUMES = {
    # Large data sources (generate samples)
    "employee_transactions": 1_000_000,  # Sample of 25M
    "actuals_history": 1_000_000,  # Sample of 50M
    "planning_submissions": 100_000,  # Sample of 15M
    
    # Medium data sources
    "employee_master": 50_000,
    "vendor_master": 120_000,
    "project_portfolio": 25_000,
    "application_inventory": 8_500,
    "asset_register": 450_000,
    
    # Small data sources (reference data)
    "department_hierarchy": 850,
    "product_catalog": 3_200,
    "value_streams": 180,
    "cost_centers": 2_400,
    "internal_orders": 9_800,
    "exchange_rates": 50_000,
    "geography": 5_600,
}

# Chunk sizes for large files
CHUNK_SIZE = 100_000

# Random seed for reproducibility
RANDOM_SEED = 42

# Date ranges
START_DATE = "-5y"
END_DATE = "today"
