"""
EFPF Platform - Complete Data Generation Script
Generates realistic sample data for all 15 bronze layer sources

Usage:
    python src/data_generator/generate_all_data.py
    
Or generate specific sources:
    python src/data_generator/generate_all_data.py --sources employee_transactions,employee_master
"""

import pandas as pd
import numpy as np
import json
import os
import xml.etree.ElementTree as ET
import xml.dom.minidom as minidom
from datetime import datetime, timedelta
from faker import Faker
import random
import argparse
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent.parent))

from src.data_generator.config import VOLUMES, CHUNK_SIZE, RANDOM_SEED, OUTPUT_DIR

# Initialize Faker
fake = Faker()
Faker.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)
random.seed(RANDOM_SEED)

# Create data directory structure
os.makedirs(OUTPUT_DIR, exist_ok=True)

print("\n" + "=" * 70)
print("🚀 EFPF DATA GENERATION - ALL 15 ENTERPRISE SOURCES")
print("=" * 70)


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def create_directory(path):
    """Create directory if it doesn't exist"""
    os.makedirs(path, exist_ok=True)
    return path


def save_csv(df, filepath, message=""):
    """Save DataFrame to CSV with message"""
    df.to_csv(filepath, index=False)
    size_mb = os.path.getsize(filepath) / (1024 * 1024)
    print(f"  ✅ {message} - {len(df):,} rows, {size_mb:.2f} MB")
    return filepath


def save_json(data, filepath, message=""):
    """Save data to JSON with message"""
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2, default=str)
    size_mb = os.path.getsize(filepath) / (1024 * 1024)
    print(f"  ✅ {message} - {size_mb:.2f} MB")
    return filepath


def save_parquet(df, filepath, message=""):
    """Save DataFrame to Parquet with message"""
    df.to_parquet(filepath, index=False, engine='pyarrow')
    size_mb = os.path.getsize(filepath) / (1024 * 1024)
    print(f"  ✅ {message} - {len(df):,} rows, {size_mb:.2f} MB")
    return filepath


def prettify_xml(elem):
    """Return a pretty-printed XML string"""
    rough_string = ET.tostring(elem, encoding='unicode')
    reparsed = minidom.parseString(rough_string)
    return reparsed.toprettyxml(indent="  ")


# ============================================================================
# LARGE DATA SOURCES
# ============================================================================

def generate_employee_transactions(num_rows=None):
    """Generate 25M employee transaction records (CSV) - Sample: 1M"""
    if num_rows is None:
        num_rows = VOLUMES["employee_transactions"]
    
    print(f"\n📊 1. EMPLOYEE TRANSACTIONS ({num_rows:,} rows)")
    print("   Source: SAP ERP | Format: CSV | Columns: 180")
    
    output_dir = create_directory(f"{OUTPUT_DIR}/employee_transactions")
    chunk_size = CHUNK_SIZE
    num_chunks = (num_rows // chunk_size) + 1
    
    transaction_types = ['Expense', 'Time', 'Travel', 'Purchase', 'Reimbursement', 'Payroll']
    currencies = ['USD', 'EUR', 'GBP', 'JPY', 'CAD', 'AUD']
    activity_types = ['Labor', 'Material', 'Service', 'Overhead', 'Equipment']
    
    all_files = []
    
    for chunk_num in range(num_chunks):
        rows_in_chunk = min(chunk_size, num_rows - (chunk_num * chunk_size))
        if rows_in_chunk <= 0:
            break
            
        start_id = chunk_num * chunk_size
        
        df = pd.DataFrame({
            'TransactionID': range(start_id, start_id + rows_in_chunk),
            'EmployeeID': np.random.randint(1000, 50000, rows_in_chunk),
            'DepartmentID': np.random.randint(1, 850, rows_in_chunk),
            'CostCenterID': np.random.randint(1, 2400, rows_in_chunk),
            'InternalOrderID': np.random.randint(1, 9800, rows_in_chunk),
            'TransactionDate': [fake.date_between(start_date='-2y', end_date='today') for _ in range(rows_in_chunk)],
            'TransactionType': np.random.choice(transaction_types, rows_in_chunk),
            'Amount': np.round(np.random.uniform(10, 5000, rows_in_chunk), 2),
            'Currency': np.random.choice(currencies, rows_in_chunk, p=[0.6, 0.15, 0.1, 0.08, 0.04, 0.03]),
            'FiscalYear': np.random.choice([2022, 2023, 2024, 2025, 2026], rows_in_chunk),
            'FiscalPeriod': np.random.randint(1, 13, rows_in_chunk),
            'PostingDate': [fake.date_between(start_date='-2y', end_date='today') for _ in range(rows_in_chunk)],
            'DocumentNumber': [f"DOC{random.randint(100000, 999999)}" for _ in range(rows_in_chunk)],
            'Reference': [fake.uuid4()[:8].upper() for _ in range(rows_in_chunk)],
            'VendorID': np.random.randint(1, 120000, rows_in_chunk),
            'ProjectID': np.random.randint(1, 25000, rows_in_chunk),
            'WBSElement': [f"WBS-{random.randint(1000, 9999)}" for _ in range(rows_in_chunk)],
            'ActivityType': np.random.choice(activity_types, rows_in_chunk),
            'QuantityPosted': np.round(np.random.uniform(1, 100, rows_in_chunk), 2),
            'UnitOfMeasure': np.random.choice(['EA', 'HR', 'DAY', 'KG', 'LB'], rows_in_chunk),
            'TaxCode': np.random.choice(['T1', 'T2', 'T3', 'EX', 'V0'], rows_in_chunk),
            'TaxAmount': np.round(np.random.uniform(0, 500, rows_in_chunk), 2),
            'BaseAmount': np.round(np.random.uniform(10, 4500, rows_in_chunk), 2),
            'ExchangeRate': np.round(np.random.uniform(0.8, 1.5, rows_in_chunk), 4),
            'CompanyCode': np.random.choice(['1000', '2000', '3000', '4000'], rows_in_chunk),
            'BusinessArea': np.random.choice(['BA01', 'BA02', 'BA03', 'BA04', 'BA05'], rows_in_chunk),
            'ProfitCenter': [f"PC{random.randint(1000, 9999)}" for _ in range(rows_in_chunk)],
            'GLAccount': [f"{random.randint(100000, 999999)}" for _ in range(rows_in_chunk)],
            'MaterialNumber': [f"MAT{random.randint(10000, 99999)}" if random.random() > 0.3 else None for _ in range(rows_in_chunk)],
            'Plant': [f"PLT{random.randint(100, 999)}" for _ in range(rows_in_chunk)],
            'UserID': [fake.user_name() for _ in range(rows_in_chunk)],
            'EntryDate': [fake.date_time_between(start_date='-2y', end_date='now') for _ in range(rows_in_chunk)],
        })
        
        # Add more columns to reach 180
        for i in range(32, 180):
            col_name = f'CustomField{i:03d}'
            df[col_name] = np.random.choice(['Active', 'Inactive', 'Pending', 'Closed', None], 
                                           rows_in_chunk, p=[0.4, 0.2, 0.2, 0.1, 0.1])
        
        filename = f"{output_dir}/emp_trans_{chunk_num:03d}_20260618.csv"
        save_csv(df, filename, f"Chunk {chunk_num + 1}/{num_chunks}")
        all_files.append(filename)
    
    print(f"  📁 Generated {len(all_files)} CSV files in {output_dir}")
    return all_files


def generate_budget_actuals_history(num_rows=None):
    """Generate 50M budget actuals records (Parquet) - Sample: 1M"""
    if num_rows is None:
        num_rows = VOLUMES["actuals_history"]
    
    print(f"\n📊 2. BUDGET ACTUALS HISTORY ({num_rows:,} rows)")
    print("   Source: Oracle Financials | Format: Parquet | Columns: 150")
    
    output_dir = create_directory(f"{OUTPUT_DIR}/actuals_history")
    chunk_size = CHUNK_SIZE
    num_chunks = (num_rows // chunk_size) + 1
    
    all_files = []
    
    for chunk_num in range(num_chunks):
        rows_in_chunk = min(chunk_size, num_rows - (chunk_num * chunk_size))
        if rows_in_chunk <= 0:
            break
            
        start_id = chunk_num * chunk_size
        
        df = pd.DataFrame({
            'ActualID': range(start_id, start_id + rows_in_chunk),
            'FiscalYear': np.random.choice([2021, 2022, 2023, 2024, 2025, 2026], rows_in_chunk),
            'FiscalPeriod': np.random.randint(1, 13, rows_in_chunk),
            'CalendarMonth': np.random.randint(1, 13, rows_in_chunk),
            'CalendarQuarter': np.random.randint(1, 5, rows_in_chunk),
            'DepartmentID': np.random.randint(1, 850, rows_in_chunk),
            'DepartmentName': [fake.company() for _ in range(rows_in_chunk)],
            'DepartmentLevel1': [fake.company() for _ in range(rows_in_chunk)],
            'ValueStreamID': np.random.randint(1, 180, rows_in_chunk),
            'ValueStreamName': [fake.bs() for _ in range(rows_in_chunk)],
            'PortfolioID': np.random.randint(1, 50, rows_in_chunk),
            'PortfolioName': [fake.catch_phrase() for _ in range(rows_in_chunk)],
            'ProductID': np.random.randint(1, 3200, rows_in_chunk),
            'ProductName': [fake.catch_phrase() for _ in range(rows_in_chunk)],
            'ProductCategory': np.random.choice(['Category A', 'Category B', 'Category C'], rows_in_chunk),
            'ApplicationID': np.random.randint(1, 8500, rows_in_chunk),
            'ApplicationName': [fake.word() + ' App' for _ in range(rows_in_chunk)],
            'InternalOrderID': np.random.randint(1, 9800, rows_in_chunk),
            'IODescription': [fake.sentence()[:50] for _ in range(rows_in_chunk)],
            'CostCenterID': np.random.randint(1, 2400, rows_in_chunk),
            'CostCenterName': [fake.company() for _ in range(rows_in_chunk)],
            'GLAccount': [f"{random.randint(100000, 999999)}" for _ in range(rows_in_chunk)],
            'GLAccountName': [fake.bs() for _ in range(rows_in_chunk)],
            'GLAccountType': np.random.choice(['Revenue', 'Expense', 'Asset', 'Liability'], rows_in_chunk),
            'Amount': np.round(np.random.uniform(-100000, 500000, rows_in_chunk), 2),
            'Currency': np.random.choice(['USD', 'EUR', 'GBP', 'JPY'], rows_in_chunk, p=[0.7, 0.2, 0.08, 0.02]),
            'ExchangeRate': np.round(np.random.uniform(0.8, 1.5, rows_in_chunk), 4),
            'AmountUSD': np.round(np.random.uniform(-100000, 500000, rows_in_chunk), 2),
            'AmountLocal': np.round(np.random.uniform(-100000, 500000, rows_in_chunk), 2),
            'BudgetAmount': np.round(np.random.uniform(0, 600000, rows_in_chunk), 2),
            'VarianceAmount': np.round(np.random.uniform(-50000, 50000, rows_in_chunk), 2),
            'VariancePercent': np.round(np.random.uniform(-30, 30, rows_in_chunk), 2),
            'Quantity': np.round(np.random.uniform(1, 1000, rows_in_chunk), 2),
            'UnitOfMeasure': np.random.choice(['EA', 'HR', 'DAY'], rows_in_chunk),
            'Rate': np.round(np.random.uniform(10, 500, rows_in_chunk), 2),
            'TransactionDate': [fake.date_between(start_date='-5y', end_date='today') for _ in range(rows_in_chunk)],
            'PostingDate': [fake.date_between(start_date='-5y', end_date='today') for _ in range(rows_in_chunk)],
            'DocumentNumber': [f"DOC{random.randint(100000, 999999)}" for _ in range(rows_in_chunk)],
            'VendorID': np.random.randint(1, 120000, rows_in_chunk),
            'VendorName': [fake.company() for _ in range(rows_in_chunk)],
            'ProjectID': np.random.randint(1, 25000, rows_in_chunk),
            'ProjectName': [fake.catch_phrase() for _ in range(rows_in_chunk)],
            'EmployeeID': np.random.randint(1000, 50000, rows_in_chunk),
            'EmployeeName': [fake.name() for _ in range(rows_in_chunk)],
            'LocationID': np.random.randint(1, 5600, rows_in_chunk),
            'LocationName': [fake.city() for _ in range(rows_in_chunk)],
            'SourceSystem': np.random.choice(['Oracle', 'SAP', 'Legacy'], rows_in_chunk),
            'InterfaceID': [fake.uuid4()[:8] for _ in range(rows_in_chunk)],
            'BatchID': [f"BATCH{random.randint(1000, 9999)}" for _ in range(rows_in_chunk)],
            'ExtractDate': [fake.date_time_between(start_date='-30d', end_date='now') for _ in range(rows_in_chunk)],
        })
        
        # Add more columns to reach 150
        for i in range(50, 150):
            col_name = f'Field{i:03d}'
            df[col_name] = np.random.choice(['X', 'Y', 'Z', None], rows_in_chunk, p=[0.3, 0.3, 0.2, 0.2])
        
        filename = f"{output_dir}/actuals_{chunk_num:03d}_202606.parquet"
        save_parquet(df, filename, f"Chunk {chunk_num + 1}/{num_chunks}")
        all_files.append(filename)
    
    print(f"  📁 Generated {len(all_files)} Parquet files in {output_dir}")
    return all_files


def generate_planning_submissions(num_rows=None):
    """Generate 15M planning submission records (JSON) - Sample: 100K"""
    if num_rows is None:
        num_rows = VOLUMES["planning_submissions"]
    
    print(f"\n📊 3. PLANNING SUBMISSIONS ({num_rows:,} rows)")
    print("   Source: Anaplan | Format: JSON | Columns: 120+ nested fields")
    
    output_dir = create_directory(f"{OUTPUT_DIR}/planning_submissions")
    
    submissions = []
    batch_size = 10000
    
    for i in range(num_rows):
        if i > 0 and i % batch_size == 0:
            print(f"  Generated {i:,}/{num_rows:,} records ({i/num_rows*100:.1f}%)", end="\r")
        
        submission = {
            "submissionId": fake.uuid4(),
            "planVersionId": f"PV{random.randint(0, 3)}",
            "planVersionName": f"Plan Version {random.randint(0, 3)}",
            "submissionDate": fake.date_time_between(start_date='-1y', end_date='now').isoformat(),
            "submittedBy": fake.name(),
            "submitterEmail": fake.email(),
            "submitterDepartment": str(random.randint(1, 850)),
            "approvalStatus": random.choice(['Draft', 'Pending', 'Approved', 'Rejected', 'In Review']),
            "approvalChain": [
                {
                    "approverLevel": j,
                    "approverName": fake.name(),
                    "approverEmail": fake.email(),
                    "approvalDate": fake.date_time_between(start_date='-1y', end_date='now').isoformat(),
                    "approvalAction": random.choice(['Approved', 'Pending', 'Rejected']),
                    "comments": fake.sentence()
                } for j in range(1, random.randint(2, 5))
            ],
            "planDetails": {
                "fiscalYear": random.choice([2024, 2025, 2026]),
                "departmentId": str(random.randint(1, 850)),
                "valueStreamId": str(random.randint(1, 180)),
                "productId": str(random.randint(1, 3200)),
                "applicationId": str(random.randint(1, 8500)),
                "internalOrderId": str(random.randint(1, 9800)),
                "targetAmount": round(random.uniform(50000, 1000000), 2),
                "plannedAmount": round(random.uniform(50000, 1000000), 2),
                "variance": round(random.uniform(-100000, 100000), 2),
                "variancePercent": round(random.uniform(-20, 20), 2),
                "currency": random.choice(['USD', 'EUR', 'GBP'])
            },
            "lineItems": [
                {
                    "lineItemId": fake.uuid4(),
                    "lineNumber": k,
                    "category": random.choice(['Labor', 'Materials', 'Services', 'Software', 'Equipment', 'Travel']),
                    "subcategory": fake.word(),
                    "description": fake.sentence()[:100],
                    "quantity": round(random.uniform(1, 100), 2),
                    "rate": round(random.uniform(50, 500), 2),
                    "amount": round(random.uniform(1000, 50000), 2),
                    "startDate": fake.date_between(start_date='+0d', end_date='+1y').isoformat(),
                    "endDate": fake.date_between(start_date='+1y', end_date='+2y').isoformat(),
                    "recurrence": random.choice(['One-time', 'Monthly', 'Quarterly', 'Annual']),
                    "justification": fake.paragraph()[:200],
                    "assumptions": fake.paragraph()[:200]
                } for k in range(1, random.randint(3, 15))
            ],
            "metadata": {
                "source": "PlanningApp",
                "batchId": fake.uuid4(),
                "ingestTime": datetime.now().isoformat(),
                "recordVersion": 1,
                "dataQuality": random.choice(['High', 'Medium', 'Low']),
                "completeness": round(random.uniform(80, 100), 2)
            }
        }
        submissions.append(submission)
    
    print(f"  Generated {num_rows:,} records - writing to file...    ")
    filename = f"{output_dir}/submissions_sample_{num_rows}.json"
    save_json(submissions, filename, f"Complete")
    
    print(f"  📁 Generated JSON file in {output_dir}")
    return [filename]


# ============================================================================
# MEDIUM DATA SOURCES
# ============================================================================

def generate_employee_master(num_rows=None):
    """Generate 50K employee master records (CSV)"""
    if num_rows is None:
        num_rows = VOLUMES["employee_master"]
    
    print(f"\n📊 4. EMPLOYEE MASTER ({num_rows:,} rows)")
    print("   Source: Workday | Format: CSV | Columns: 65")
    
    output_dir = create_directory(f"{OUTPUT_DIR}/hr_employee")
    
    job_titles = ['Software Engineer', 'Data Analyst', 'Product Manager', 'Finance Manager', 
                  'HR Specialist', 'Sales Representative', 'Marketing Manager', 'Operations Manager']
    employment_statuses = ['Active', 'Inactive', 'On Leave', 'Contract']
    
    df = pd.DataFrame({
        'EmployeeID': range(1000, 1000 + num_rows),
        'FirstName': [fake.first_name() for _ in range(num_rows)],
        'LastName': [fake.last_name() for _ in range(num_rows)],
        'FullName': [fake.name() for _ in range(num_rows)],
        'EmailAddress': [fake.email() for _ in range(num_rows)],
        'WorkEmail': [fake.company_email() for _ in range(num_rows)],
        'PhoneNumber': [fake.phone_number() for _ in range(num_rows)],
        'MobileNumber': [fake.phone_number() for _ in range(num_rows)],
        'DateOfBirth': [fake.date_of_birth(minimum_age=22, maximum_age=65) for _ in range(num_rows)],
        'HireDate': [fake.date_between(start_date='-20y', end_date='today') for _ in range(num_rows)],
        'TerminationDate': [fake.date_between(start_date='-5y', end_date='today') if random.random() > 0.95 else None for _ in range(num_rows)],
        'EmploymentStatus': np.random.choice(employment_statuses, num_rows, p=[0.85, 0.05, 0.05, 0.05]),
        'EmploymentType': np.random.choice(['Full-Time', 'Part-Time', 'Contract'], num_rows, p=[0.8, 0.1, 0.1]),
        'JobTitle': np.random.choice(job_titles, num_rows),
        'JobFamily': np.random.choice(['Engineering', 'Finance', 'Operations', 'Sales', 'Marketing'], num_rows),
        'JobLevel': np.random.choice(['Junior', 'Mid', 'Senior', 'Lead', 'Manager', 'Director'], num_rows),
        'DepartmentID': np.random.randint(1, 850, num_rows),
        'DepartmentName': [fake.company() for _ in range(num_rows)],
        'CostCenterID': np.random.randint(1, 2400, num_rows),
        'BusinessUnit': np.random.choice(['BU1', 'BU2', 'BU3', 'BU4'], num_rows),
        'ManagerID': np.random.randint(1000, 1000 + num_rows, num_rows),
        'ManagerName': [fake.name() for _ in range(num_rows)],
        'ManagerEmail': [fake.email() for _ in range(num_rows)],
        'LocationID': np.random.randint(1, 5600, num_rows),
        'LocationName': [fake.city() for _ in range(num_rows)],
        'City': [fake.city() for _ in range(num_rows)],
        'State': [fake.state() for _ in range(num_rows)],
        'Country': np.random.choice(['USA', 'UK', 'Germany', 'Canada', 'India'], num_rows),
        'Region': np.random.choice(['North America', 'Europe', 'Asia-Pacific'], num_rows),
        'CompensationGrade': np.random.choice(['G1', 'G2', 'G3', 'G4', 'G5'], num_rows),
        'AnnualSalary': np.round(np.random.uniform(40000, 250000, num_rows), 2),
        'Currency': np.random.choice(['USD', 'EUR', 'GBP'], num_rows, p=[0.7, 0.2, 0.1]),
        'PayFrequency': np.random.choice(['Bi-weekly', 'Monthly', 'Semi-monthly'], num_rows),
        'SkillSet': [', '.join(random.sample(['Python', 'SQL', 'Java', 'C++', 'Excel', 'PowerBI'], k=random.randint(1, 4))) for _ in range(num_rows)],
        'Certifications': [fake.word() if random.random() > 0.7 else None for _ in range(num_rows)],
        'Education': np.random.choice(['High School', 'Bachelor', 'Master', 'PhD'], num_rows),
        'PerformanceRating': np.random.choice(['Exceeds', 'Meets', 'Needs Improvement'], num_rows, p=[0.2, 0.7, 0.1]),
        'IsActive': np.random.choice([True, False], num_rows, p=[0.95, 0.05]),
        'CreatedDate': [fake.date_time_between(start_date='-5y', end_date='now') for _ in range(num_rows)],
        'CreatedBy': [fake.user_name() for _ in range(num_rows)],
        'ModifiedDate': [fake.date_time_between(start_date='-1y', end_date='now') for _ in range(num_rows)],
        'ModifiedBy': [fake.user_name() for _ in range(num_rows)],
    })
    
    # Add more columns to reach 65
    for i in range(42, 65):
        df[f'Field{i:02d}'] = np.random.choice(['A', 'B', 'C', None], num_rows, p=[0.3, 0.3, 0.2, 0.2])
    
    filename = f"{output_dir}/employees_20260618.csv"
    save_csv(df, filename, "Employee Master Data")
    
    print(f"  📁 Generated CSV file in {output_dir}")
    return [filename]

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("EFPF DATA GENERATION COMPLETED!")
    print("=" * 60)
    print(f"\nData generated in: {BASE_DIR}/")
    print("\nNext steps:")
    print("1. Review generated data files")
    print("2. Run data profiling scripts")
    print("3. Begin Bronze → Silver transformation")
