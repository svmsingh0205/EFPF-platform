"""
Verify Generated Data Quality and Statistics
Runs after generate_100m_rows.py completes
"""

import os
import json
import pandas as pd
import xml.etree.ElementTree as ET
from pathlib import Path

OUTPUT_DIR = "data/bronze"

def check_directory_structure():
    """Verify all directories exist"""
    print("=" * 80)
    print("📁 Checking Directory Structure...")
    print("=" * 80)
    
    expected_dirs = [
        "employee_transactions_csv",
        "actuals_history_parquet",
        "planning_submissions_json",
        "vendor_invoices_excel",
        "project_budgets_xml",
        "email_requests_unstructured",
        "audit_logs_json",
        "forecast_models_excel"
    ]
    
    all_exist = True
    for dirname in expected_dirs:
        path = os.path.join(OUTPUT_DIR, dirname)
        exists = os.path.exists(path)
        status = "✓" if exists else "✗"
        print(f"  {status} {dirname}")
        if not exists:
            all_exist = False
    
    if all_exist:
        print("\n✅ All directories exist!")
    else:
        print("\n❌ Some directories missing!")
    
    return all_exist

def count_files_and_size():
    """Count total files and size"""
    print("\n" + "=" * 80)
    print("📊 File Count and Size Analysis...")
    print("=" * 80)
    
    formats = {
        "CSV": "employee_transactions_csv",
        "Parquet": "actuals_history_parquet",
        "JSON (Planning)": "planning_submissions_json",
        "Excel (Invoices)": "vendor_invoices_excel",
        "XML": "project_budgets_xml",
        "Text": "email_requests_unstructured",
        "JSON (Audit)": "audit_logs_json",
        "Excel (Forecast)": "forecast_models_excel"
    }
    
    total_files = 0
    total_size = 0
    
    for format_name, dirname in formats.items():
        path = os.path.join(OUTPUT_DIR, dirname)
        if not os.path.exists(path):
            continue
        
        files = list(Path(path).glob("*.*"))
        file_count = len(files)
        
        folder_size = sum(f.stat().st_size for f in files if f.is_file())
        
        print(f"\n  {format_name}:")
        print(f"    Files: {file_count}")
        print(f"    Size:  {folder_size / (1024**3):.2f} GB ({folder_size / (1024**2):.0f} MB)")
        
        total_files += file_count
        total_size += folder_size
    
    print("\n" + "-" * 80)
    print(f"  TOTAL FILES: {total_files}")
    print(f"  TOTAL SIZE:  {total_size / (1024**3):.2f} GB ({total_size / (1024**2):.0f} MB)")
    print("=" * 80)
    
    return total_files, total_size

def verify_csv_data():
    """Verify CSV file structure and data quality"""
    print("\n" + "=" * 80)
    print("📄 Verifying CSV Data...")
    print("=" * 80)
    
    csv_dir = os.path.join(OUTPUT_DIR, "employee_transactions_csv")
    csv_files = list(Path(csv_dir).glob("*.csv"))
    
    if not csv_files:
        print("  ❌ No CSV files found!")
        return False
    
    # Check first file
    first_file = csv_files[0]
    print(f"\n  Checking: {first_file.name}")
    
    df = pd.read_csv(first_file, nrows=1000)
    
    print(f"  ✓ Columns: {len(df.columns)}")
    print(f"  ✓ Sample rows loaded: {len(df)}")
    
    expected_cols = ['TransactionID', 'EmployeeID', 'Department', 'Amount', 'Currency', 'Status']
    missing_cols = [col for col in expected_cols if col not in df.columns]
    
    if missing_cols:
        print(f"  ⚠️  Missing columns: {missing_cols}")
    else:
        print(f"  ✓ All expected columns present")
    
    # Data quality checks
    print(f"\n  Data Quality:")
    print(f"    • Null TransactionIDs: {df['TransactionID'].isnull().sum()}")
    print(f"    • Null Amounts: {df['Amount'].isnull().sum()}")
    print(f"    • Amount range: ${df['Amount'].min():.2f} to ${df['Amount'].max():,.2f}")
    print(f"    • Unique Departments: {df['Department'].nunique()}")
    print(f"    • Currencies: {df['Currency'].unique()}")
    
    return True

def verify_parquet_data():
    """Verify Parquet file structure"""
    print("\n" + "=" * 80)
    print("📦 Verifying Parquet Data...")
    print("=" * 80)
    
    parquet_dir = os.path.join(OUTPUT_DIR, "actuals_history_parquet")
    parquet_files = list(Path(parquet_dir).glob("*.parquet"))
    
    if not parquet_files:
        print("  ❌ No Parquet files found!")
        return False
    
    # Check first file
    first_file = parquet_files[0]
    print(f"\n  Checking: {first_file.name}")
    
    df = pd.read_parquet(first_file)
    
    print(f"  ✓ Columns: {len(df.columns)}")
    print(f"  ✓ Rows: {len(df):,}")
    
    print(f"\n  Data Quality:")
    print(f"    • Budget Amount range: ${df['BudgetAmount'].min():.2f} to ${df['BudgetAmount'].max():,.2f}")
    print(f"    • Actual Amount range: ${df['ActualAmount'].min():.2f} to ${df['ActualAmount'].max():,.2f}")
    print(f"    • Variance range: ${df['Variance'].min():.2f} to ${df['Variance'].max():,.2f}")
    print(f"    • Unique Fiscal Years: {sorted(df['FiscalYear'].unique())}")
    
    return True

def verify_json_data():
    """Verify JSON file structure"""
    print("\n" + "=" * 80)
    print("📋 Verifying JSON Data...")
    print("=" * 80)
    
    json_dir = os.path.join(OUTPUT_DIR, "planning_submissions_json")
    json_files = list(Path(json_dir).glob("*.json"))
    
    if not json_files:
        print("  ❌ No JSON files found!")
        return False
    
    # Check first file
    first_file = json_files[0]
    print(f"\n  Checking: {first_file.name}")
    
    with open(first_file, 'r') as f:
        data = json.load(f)
    
    print(f"  ✓ Records: {len(data):,}")
    
    if data:
        first_record = data[0]
        print(f"\n  Sample Record Structure:")
        print(f"    • Has submissionId: {'submissionId' in first_record}")
        print(f"    • Has planVersion: {'planVersion' in first_record}")
        print(f"    • Has amounts: {'amounts' in first_record}")
        print(f"    • Has workflow: {'workflow' in first_record}")
        
        if 'amounts' in first_record:
            print(f"    • Target: ${first_record['amounts'].get('target', 0):,.2f}")
            print(f"    • Currency: {first_record['amounts'].get('currency', 'N/A')}")
    
    return True

def verify_excel_data():
    """Verify Excel file structure"""
    print("\n" + "=" * 80)
    print("📊 Verifying Excel Data...")
    print("=" * 80)
    
    excel_dir = os.path.join(OUTPUT_DIR, "vendor_invoices_excel")
    excel_files = list(Path(excel_dir).glob("*.xlsx"))
    
    if not excel_files:
        print("  ❌ No Excel files found!")
        return False
    
    # Check first file
    first_file = excel_files[0]
    print(f"\n  Checking: {first_file.name}")
    
    try:
        # Read first sheet
        df = pd.read_excel(first_file, sheet_name=0, nrows=100)
        
        print(f"  ✓ Columns: {len(df.columns)}")
        print(f"  ✓ Sample rows: {len(df)}")
        
        if 'InvoiceAmount' in df.columns:
            print(f"\n  Data Quality:")
            print(f"    • Amount range: ${df['InvoiceAmount'].min():.2f} to ${df['InvoiceAmount'].max():,.2f}")
            print(f"    • Payment Statuses: {df['PaymentStatus'].unique()}")
        
        # Count sheets
        xl_file = pd.ExcelFile(first_file)
        print(f"    • Total sheets: {len(xl_file.sheet_names)}")
        
    except Exception as e:
        print(f"  ⚠️  Error reading Excel: {e}")
        return False
    
    return True

def verify_xml_data():
    """Verify XML file structure"""
    print("\n" + "=" * 80)
    print("🗂️ Verifying XML Data...")
    print("=" * 80)
    
    xml_dir = os.path.join(OUTPUT_DIR, "project_budgets_xml")
    xml_files = list(Path(xml_dir).glob("*.xml"))
    
    if not xml_files:
        print("  ❌ No XML files found!")
        return False
    
    # Check first file
    first_file = xml_files[0]
    print(f"\n  Checking: {first_file.name}")
    
    try:
        tree = ET.parse(first_file)
        root = tree.getroot()
        
        projects = root.findall('Project')
        print(f"  ✓ Projects in file: {len(projects)}")
        
        if projects:
            first_project = projects[0]
            print(f"\n  Sample Project:")
            print(f"    • ProjectID: {first_project.find('ProjectID').text if first_project.find('ProjectID') is not None else 'N/A'}")
            print(f"    • Department: {first_project.find('Department').text if first_project.find('Department') is not None else 'N/A'}")
            print(f"    • Status: {first_project.find('Status').text if first_project.find('Status') is not None else 'N/A'}")
            
            budget = first_project.find('Budget')
            if budget is not None:
                total = budget.find('Total')
                if total is not None:
                    print(f"    • Budget: {total.get('currency')} {total.text}")
        
    except Exception as e:
        print(f"  ⚠️  Error parsing XML: {e}")
        return False
    
    return True

def verify_text_data():
    """Verify unstructured text files"""
    print("\n" + "=" * 80)
    print("📧 Verifying Unstructured Text Data...")
    print("=" * 80)
    
    text_dir = os.path.join(OUTPUT_DIR, "email_requests_unstructured")
    text_files = list(Path(text_dir).glob("*.txt"))
    
    if not text_files:
        print("  ❌ No text files found!")
        return False
    
    # Check first file
    first_file = text_files[0]
    print(f"\n  Checking: {first_file.name}")
    
    with open(first_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    emails = content.split('=' * 80)
    emails = [e.strip() for e in emails if e.strip()]
    
    print(f"  ✓ Email requests: {len(emails):,}")
    print(f"  ✓ File size: {len(content) / 1024:.0f} KB")
    
    # Sample first email
    if emails:
        first_email = emails[0][:200]
        print(f"\n  Sample Email (first 200 chars):")
        print(f"    {first_email}...")
    
    return True

def generate_summary_report():
    """Generate final summary"""
    print("\n" + "=" * 80)
    print("📋 VERIFICATION SUMMARY")
    print("=" * 80)
    
    checks = {
        "Directory Structure": check_directory_structure(),
        "CSV Data": verify_csv_data(),
        "Parquet Data": verify_parquet_data(),
        "JSON Data": verify_json_data(),
        "Excel Data": verify_excel_data(),
        "XML Data": verify_xml_data(),
        "Text Data": verify_text_data()
    }
    
    print("\n" + "=" * 80)
    print("✅ VERIFICATION RESULTS:")
    print("=" * 80)
    
    for check_name, passed in checks.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"  {status} - {check_name}")
    
    all_passed = all(checks.values())
    
    print("\n" + "=" * 80)
    if all_passed:
        print("🎉 ALL CHECKS PASSED! Data generation successful!")
    else:
        print("⚠️  SOME CHECKS FAILED. Review output above.")
    print("=" * 80)
    
    return all_passed

def main():
    """Main verification"""
    print("\n")
    print("=" * 80)
    print("🔍 EFPF Data Generation - Verification Script")
    print("=" * 80)
    print("\nThis script verifies the generated 100M row dataset.")
    print("=" * 80)
    
    if not os.path.exists(OUTPUT_DIR):
        print(f"\n❌ ERROR: Output directory not found: {OUTPUT_DIR}")
        print("Please run generate_100m_rows.py first!")
        return
    
    # Run all checks
    total_files, total_size = count_files_and_size()
    
    # Run verifications
    generate_summary_report()
    
    print("\n✨ Verification complete!")
    print("\nNext steps:")
    print("  1. Review any failed checks above")
    print("  2. Load data to SQL Server")
    print("  3. Build ETL pipelines")
    print("  4. Create dashboards")
    print("\n" + "=" * 80)

if __name__ == "__main__":
    main()
