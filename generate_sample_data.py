"""
EFPF Platform - Complete Data Generation Script
Run this to generate all 15 data sources with realistic sample data

Usage:
    python generate_sample_data.py
    
Or specify size:
    python generate_sample_data.py --small   # Quick test (100 rows each)
    python generate_sample_data.py --medium  # Medium size (default)
    python generate_sample_data.py --large   # Full size (takes time!)
"""

import pandas as pd
import numpy as np
import json
import os
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from faker import Faker
import random
import argparse

# Initialize
fake = Faker()
Faker.seed(42)
np.random.seed(42)
random.seed(42)

# Size presets
SIZE_PRESETS = {
    'small': {
        'emp_trans': 1000, 'actuals': 1000, 'planning_sub': 100,
        'emp_master': 500, 'vendor': 1000, 'projects': 250,
        'apps': 85, 'assets': 4500, 'depts': 85, 'products': 320,
        'vs': 18, 'cc': 240, 'io': 980, 'rates': 500, 'geo': 560
    },
    'medium': {
        'emp_trans': 100000, 'actuals': 100000, 'planning_sub': 10000,
        'emp_master': 5000, 'vendor': 12000, 'projects': 2500,
        'apps': 850, 'assets': 45000, 'depts': 850, 'products': 3200,
        'vs': 180, 'cc': 2400, 'io': 9800, 'rates': 5000, 'geo': 5600
    },
    'large': {
        'emp_trans': 1000000, 'actuals': 1000000, 'planning_sub': 100000,
        'emp_master': 50000, 'vendor': 120000, 'projects': 25000,
        'apps': 8500, 'assets': 450000, 'depts': 850, 'products': 3200,
        'vs': 180, 'cc': 2400, 'io': 9800, 'rates': 50000, 'geo': 5600
    }
}

def create_dir(path):
    os.makedirs(path, exist_ok=True)
    return path

def save_csv(df, path, msg=""):
    df.to_csv(path, index=False)
    print(f"  ✅ {msg} - {len(df):,} rows, {os.path.getsize(path)/(1024*1024):.2f} MB")

def save_json(data, path, msg=""):
    with open(path, 'w') as f:
        json.dump(data, f, indent=2, default=str)
    print(f"  ✅ {msg} - {os.path.getsize(path)/(1024*1024):.2f} MB")

def save_parquet(df, path, msg=""):
    df.to_parquet(path, index=False)
    print(f"  ✅ {msg} - {len(df):,} rows, {os.path.getsize(path)/(1024*1024):.2f} MB")

print("\n" + "=" * 70)
print("🚀 EFPF DATA GENERATION - ALL 15 ENTERPRISE SOURCES")
print("=" * 70)

# Parse arguments
parser = argparse.ArgumentParser()
parser.add_argument('--small', action='store_true', help='Generate small dataset (fast)')
parser.add_argument('--medium', action='store_true', help='Generate medium dataset (default)')
parser.add_argument('--large', action='store_true', help='Generate large dataset (slow)')
args = parser.parse_args()

if args.small:
    SIZE = 'small'
elif args.large:
    SIZE = 'large'
else:
    SIZE = 'medium'

SIZES = SIZE_PRESETS[SIZE]
print(f"\n📏 Dataset Size: {SIZE.upper()}")
print(f"💾 Output Directory: data/bronze/")
print("\n" + "-" * 70)

# Create base directory
BASE = "data/bronze"
create_dir(BASE)

# ============================================================================
# 1. EMPLOYEE TRANSACTIONS (CSV)
# ============================================================================
print("\n📊 1. EMPLOYEE TRANSACTIONS")
print("   Source: SAP ERP | Format: CSV | Columns: 50")

dir1 = create_dir(f"{BASE}/employee_transactions")
n = SIZES['emp_trans']

df1 = pd.DataFrame({
    'TransactionID': range(n),
    'EmployeeID': np.random.randint(1000, 50000, n),
    'DepartmentID': np.random.randint(1, 850, n),
    'CostCenterID': np.random.randint(1, 2400, n),
    'InternalOrderID': np.random.randint(1, 9800, n),
    'TransactionDate': [fake.date_between(start_date='-2y') for _ in range(n)],
    'TransactionType': np.random.choice(['Expense', 'Time', 'Travel', 'Purchase'], n),
    'Amount': np.round(np.random.uniform(10, 5000, n), 2),
    'Currency': np.random.choice(['USD', 'EUR', 'GBP'], n, p=[0.7, 0.2, 0.1]),
    'FiscalYear': np.random.choice([2024, 2025, 2026], n),
    'FiscalPeriod': np.random.randint(1, 13, n),
    'DocumentNumber': [f"DOC{random.randint(100000, 999999)}" for _ in range(n)],
    'VendorID': np.random.randint(1, 120000, n),
    'ProjectID': np.random.randint(1, 25000, n),
    'ActivityType': np.random.choice(['Labor', 'Material', 'Service'], n),
    'QuantityPosted': np.round(np.random.uniform(1, 100, n), 2),
    'TaxAmount': np.round(np.random.uniform(0, 500, n), 2),
})

for i in range(17, 50):
    df1[f'Field{i}'] = np.random.choice(['A', 'B', 'C', None], n, p=[0.3, 0.3, 0.2, 0.2])

save_csv(df1, f"{dir1}/emp_trans_20260618.csv", "Employee Transactions")

# ============================================================================
# 2. BUDGET ACTUALS HISTORY (Parquet)
# ============================================================================
print("\n📊 2. BUDGET ACTUALS HISTORY")
print("   Source: Oracle Financials | Format: Parquet | Columns: 50")

dir2 = create_dir(f"{BASE}/actuals_history")
n = SIZES['actuals']

df2 = pd.DataFrame({
    'ActualID': range(n),
    'FiscalYear': np.random.choice([2022, 2023, 2024, 2025], n),
    'FiscalPeriod': np.random.randint(1, 13, n),
    'DepartmentID': np.random.randint(1, 850, n),
    'DepartmentName': [fake.company() for _ in range(n)],
    'ValueStreamID': np.random.randint(1, 180, n),
    'ProductID': np.random.randint(1, 3200, n),
    'ApplicationID': np.random.randint(1, 8500, n),
    'InternalOrderID': np.random.randint(1, 9800, n),
    'GLAccount': [f"{random.randint(100000, 999999)}" for _ in range(n)],
    'Amount': np.round(np.random.uniform(-100000, 500000, n), 2),
    'Currency': np.random.choice(['USD', 'EUR', 'GBP'], n, p=[0.7, 0.2, 0.1]),
    'BudgetAmount': np.round(np.random.uniform(0, 600000, n), 2),
    'VarianceAmount': np.round(np.random.uniform(-50000, 50000, n), 2),
    'TransactionDate': [fake.date_between(start_date='-3y') for _ in range(n)],
})

for i in range(15, 50):
    df2[f'Field{i}'] = np.random.choice(['X', 'Y', 'Z'], n)

save_parquet(df2, f"{dir2}/actuals_202606.parquet", "Budget Actuals")

# ============================================================================
# 3. PLANNING SUBMISSIONS (JSON)
# ============================================================================
print("\n📊 3. PLANNING SUBMISSIONS")
print("   Source: Anaplan | Format: JSON | Nested structure")

dir3 = create_dir(f"{BASE}/planning_submissions")
n = SIZES['planning_sub']

submissions = []
for i in range(n):
    if i % 1000 == 0 and i > 0:
        print(f"  Progress: {i:,}/{n:,} ({i/n*100:.0f}%)", end='\r')
    
    submissions.append({
        "submissionId": fake.uuid4(),
        "planVersionId": f"PV{random.randint(0, 3)}",
        "submissionDate": fake.date_time_this_year().isoformat(),
        "submittedBy": fake.name(),
        "submitterEmail": fake.email(),
        "approvalStatus": random.choice(['Draft', 'Pending', 'Approved']),
        "planDetails": {
            "fiscalYear": random.choice([2025, 2026]),
            "departmentId": str(random.randint(1, 850)),
            "valueStreamId": str(random.randint(1, 180)),
            "productId": str(random.randint(1, 3200)),
            "targetAmount": round(random.uniform(50000, 1000000), 2),
            "plannedAmount": round(random.uniform(50000, 1000000), 2),
            "currency": random.choice(['USD', 'EUR', 'GBP'])
        },
        "lineItems": [
            {
                "category": random.choice(['Labor', 'Materials', 'Services']),
                "description": fake.sentence()[:50],
                "quantity": round(random.uniform(1, 100), 2),
                "rate": round(random.uniform(50, 500), 2),
                "amount": round(random.uniform(1000, 50000), 2)
            } for _ in range(random.randint(1, 5))
        ]
    })

print(f"  Progress: {n:,}/{n:,} (100%)        ")
save_json(submissions, f"{dir3}/submissions_{n}.json", "Planning Submissions")

# ============================================================================
# 4. EMPLOYEE MASTER (CSV)
# ============================================================================
print("\n📊 4. EMPLOYEE MASTER")
print("   Source: Workday | Format: CSV | Columns: 35")

dir4 = create_dir(f"{BASE}/hr_employee")
n = SIZES['emp_master']

df4 = pd.DataFrame({
    'EmployeeID': range(1000, 1000 + n),
    'FirstName': [fake.first_name() for _ in range(n)],
    'LastName': [fake.last_name() for _ in range(n)],
    'Email': [fake.email() for _ in range(n)],
    'Phone': [fake.phone_number() for _ in range(n)],
    'HireDate': [fake.date_between(start_date='-10y') for _ in range(n)],
    'EmploymentStatus': np.random.choice(['Active', 'Inactive'], n, p=[0.95, 0.05]),
    'JobTitle': [fake.job() for _ in range(n)],
    'DepartmentID': np.random.randint(1, 850, n),
    'ManagerID': np.random.randint(1000, 1000 + n, n),
    'Location': [fake.city() for _ in range(n)],
    'AnnualSalary': np.round(np.random.uniform(40000, 250000, n), 2),
    'Currency': 'USD',
    'IsActive': np.random.choice([True, False], n, p=[0.95, 0.05]),
})

for i in range(14, 35):
    df4[f'Field{i}'] = np.random.choice(['A', 'B', None], n, p=[0.4, 0.4, 0.2])

save_csv(df4, f"{dir4}/employees_20260618.csv", "Employee Master")

# ============================================================================
# 5. VENDOR MASTER (XML)
# ============================================================================
print("\n📊 5. VENDOR MASTER")
print("   Source: Ariba | Format: XML")

dir5 = create_dir(f"{BASE}/vendor_master")
n = SIZES['vendor']

root = ET.Element("Vendors")
for i in range(min(n, 1000)):  # XML sample only (large files slow)
    if i % 100 == 0 and i > 0:
        print(f"  Progress: {i}/1000", end='\r')
    vendor = ET.SubElement(root, "Vendor")
    ET.SubElement(vendor, "VendorID").text = str(100000 + i)
    ET.SubElement(vendor, "VendorName").text = fake.company()
    ET.SubElement(vendor, "Category").text = random.choice(['IT', 'Services', 'Materials'])
    ET.SubElement(vendor, "TaxID").text = fake.ssn()
    ET.SubElement(vendor, "Contact").text = fake.name()
    ET.SubElement(vendor, "Email").text = fake.email()
    ET.SubElement(vendor, "Phone").text = fake.phone_number()
    ET.SubElement(vendor, "City").text = fake.city()
    ET.SubElement(vendor, "Country").text = fake.country()
    ET.SubElement(vendor, "CreditLimit").text = str(round(random.uniform(10000, 1000000), 2))
    ET.SubElement(vendor, "IsActive").text = str(random.choice([True, False]))

tree = ET.ElementTree(root)
filepath = f"{dir5}/vendors_20260615.xml"
tree.write(filepath, encoding='utf-8', xml_declaration=True)
print(f"  ✅ Vendor Master - 1000 records (XML), {os.path.getsize(filepath)/(1024*1024):.2f} MB")

# ============================================================================
# 6-15: REMAINING SOURCES (Compact generation)
# ============================================================================

# 6. Projects
print("\n📊 6. PROJECT PORTFOLIO")
dir6 = create_dir(f"{BASE}/project_portfolio")
n = SIZES['projects']
projects = [{"projectId": fake.uuid4(), "name": fake.catch_phrase(), 
             "budget": round(random.uniform(100000, 5000000), 2),
             "status": random.choice(['Active', 'Complete', 'On Hold'])} for _ in range(n)]
save_json(projects, f"{dir6}/projects_20260618.json", "Projects")

# 7. Applications
print("\n📊 7. APPLICATION INVENTORY")
dir7 = create_dir(f"{BASE}/application_inventory")
n = SIZES['apps']
df7 = pd.DataFrame({
    'ApplicationID': range(1, n+1),
    'Name': [fake.word() + ' App' for _ in range(n)],
    'Owner': [fake.name() for _ in range(n)],
    'Cost': np.round(np.random.uniform(10000, 500000, n), 2),
    'IsActive': np.random.choice([True, False], n, p=[0.9, 0.1])
})
for i in range(5, 20):
    df7[f'Field{i}'] = fake.word()
save_csv(df7, f"{dir7}/applications_20260615.csv", "Applications")

# 8. Assets
print("\n📊 8. ASSET REGISTER")
dir8 = create_dir(f"{BASE}/asset_register")
n = SIZES['assets']
df8 = pd.DataFrame({
    'AssetID': range(1, n+1),
    'AssetTag': [f"ASSET{random.randint(10000, 99999)}" for _ in range(n)],
    'Description': [fake.catch_phrase() for _ in range(n)],
    'PurchaseDate': [fake.date_between(start_date='-5y') for _ in range(n)],
    'PurchasePrice': np.round(np.random.uniform(1000, 100000, n), 2),
    'CurrentValue': np.round(np.random.uniform(500, 80000, n), 2)
})
save_parquet(df8, f"{dir8}/assets_202606.parquet", "Assets")

# 9. Departments
print("\n📊 9. DEPARTMENT HIERARCHY")
dir9 = create_dir(f"{BASE}/department_hierarchy")
n = SIZES['depts']
df9 = pd.DataFrame({
    'DepartmentID': range(1, n+1),
    'DepartmentName': [fake.company() for _ in range(n)],
    'ParentDepartmentID': [random.randint(1, n) if i > 10 else None for i in range(n)],
    'Head': [fake.name() for _ in range(n)],
    'IsActive': True
})
save_csv(df9, f"{dir9}/departments_20260615.csv", "Departments")

# 10. Products
print("\n📊 10. PRODUCT CATALOG")
dir10 = create_dir(f"{BASE}/product_catalog")
n = SIZES['products']
products = [{"productId": str(i), "name": fake.catch_phrase(), 
             "category": random.choice(['Cat A', 'Cat B', 'Cat C']),
             "isActive": True} for i in range(1, n+1)]
save_json(products, f"{dir10}/products_20260618.json", "Products")

# 11. Value Streams
print("\n📊 11. VALUE STREAM MAPPING")
dir11 = create_dir(f"{BASE}/value_streams")
n = SIZES['vs']
df11 = pd.DataFrame({
    'ValueStreamID': range(1, n+1),
    'ValueStreamName': [fake.bs() for _ in range(n)],
    'PortfolioID': np.random.randint(1, 20, n),
    'Lead': [fake.name() for _ in range(n)],
    'Budget': np.round(np.random.uniform(1000000, 50000000, n), 2)
})
save_csv(df11, f"{dir11}/value_streams_202606.csv", "Value Streams")

# 12. Cost Centers
print("\n📊 12. COST CENTER MASTER")
dir12 = create_dir(f"{BASE}/cost_centers")
n = SIZES['cc']
df12 = pd.DataFrame({
    'CostCenterID': range(1, n+1),
    'CostCenterCode': [f"CC{random.randint(1000, 9999)}" for _ in range(n)],
    'Name': [fake.company() for _ in range(n)],
    'DepartmentID': np.random.randint(1, 850, n),
    'IsActive': True
})
save_csv(df12, f"{dir12}/cost_centers_20260615.csv", "Cost Centers")

# 13. Internal Orders
print("\n📊 13. INTERNAL ORDER MASTER")
dir13 = create_dir(f"{BASE}/internal_orders")
n = SIZES['io']
df13 = pd.DataFrame({
    'InternalOrderID': range(1, n+1),
    'OrderNumber': [f"IO{random.randint(100000, 999999)}" for _ in range(n)],
    'Description': [fake.sentence()[:50] for _ in range(n)],
    'CostCenterID': np.random.randint(1, 2400, n),
    'PlannedCost': np.round(np.random.uniform(10000, 500000, n), 2),
    'ActualCost': np.round(np.random.uniform(10000, 500000, n), 2)
})
save_csv(df13, f"{dir13}/internal_orders_20260618.csv", "Internal Orders")

# 14. Currency Rates
print("\n📊 14. CURRENCY EXCHANGE RATES")
dir14 = create_dir(f"{BASE}/exchange_rates")
n = SIZES['rates']
rates = []
for i in range(n):
    rates.append({
        "effectiveDate": fake.date_between(start_date='-2y').isoformat(),
        "fromCurrency": random.choice(['USD', 'EUR', 'GBP']),
        "toCurrency": random.choice(['USD', 'EUR', 'GBP', 'JPY']),
        "exchangeRate": round(random.uniform(0.5, 2.0), 4)
    })
save_json(rates, f"{dir14}/rates_20260618.json", "Exchange Rates")

# 15. Geography
print("\n📊 15. GEOGRAPHY MASTER")
dir15 = create_dir(f"{BASE}/geography")
n = SIZES['geo']
df15 = pd.DataFrame({
    'GeographyID': range(1, n+1),
    'LocationCode': [fake.country_code() for _ in range(n)],
    'LocationName': [fake.city() for _ in range(n)],
    'Country': [fake.country() for _ in range(n)],
    'Region': np.random.choice(['North America', 'Europe', 'Asia-Pacific'], n),
    'IsActive': True
})
save_csv(df15, f"{dir15}/geography_Q2_2026.csv", "Geography")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 70)
print("✅ DATA GENERATION COMPLETE!")
print("=" * 70)
print(f"\n📊 Generated {15} data sources in: data/bronze/")
print(f"📏 Dataset size: {SIZE.upper()}")
print("\n📁 Data Sources:")
print("   1. Employee Transactions     (CSV)")
print("   2. Budget Actuals History    (Parquet)")
print("   3. Planning Submissions      (JSON)")
print("   4. Employee Master           (CSV)")
print("   5. Vendor Master             (XML)")
print("   6. Project Portfolio         (JSON)")
print("   7. Application Inventory     (CSV)")
print("   8. Asset Register            (Parquet)")
print("   9. Department Hierarchy      (CSV)")
print("   10. Product Catalog          (JSON)")
print("   11. Value Stream Mapping     (CSV)")
print("   12. Cost Center Master       (CSV)")
print("   13. Internal Order Master    (CSV)")
print("   14. Currency Exchange Rates  (JSON)")
print("   15. Geography Master         (CSV)")

print("\n🚀 Next Steps:")
print("   1. Review generated data: data/bronze/")
print("   2. Run data profiling: python src/data_profiler.py")
print("   3. Start Bronze → Silver pipeline")
print("\n" + "=" * 70)
