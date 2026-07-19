"""
Generate 100 Million Rows of Enterprise Financial Data
Supports: CSV, Excel, JSON, Parquet, XML, and Unstructured formats
"""

import pandas as pd
import numpy as np
import json
import random
import os
from datetime import datetime, timedelta
from faker import Faker
from tqdm import tqdm
import warnings
warnings.filterwarnings('ignore')

# Initialize
fake = Faker()
np.random.seed(42)
random.seed(42)

# Configuration
OUTPUT_DIR = "data/bronze"
CHUNK_SIZE = 100000  # Process 100K rows at a time

# Master Data
DEPARTMENTS = [
    "Finance", "IT", "HR", "Sales", "Marketing", "Operations", "Engineering",
    "Customer Service", "Product", "Legal", "Procurement", "Supply Chain",
    "R&D", "Quality Assurance", "Business Development", "Analytics", "Security",
    "Compliance", "Risk Management", "Internal Audit", "Treasury", "Tax",
    "Corporate Strategy", "Investor Relations", "Communications", "Facilities",
    "Training", "Talent Acquisition", "Payroll", "Benefits", "Manufacturing",
    "Logistics", "Distribution", "Retail Operations", "E-commerce", "Digital",
    "Innovation", "Data Science", "Cloud Services", "Infrastructure", "Support",
    "Project Management", "Portfolio Management", "Program Management", "Planning",
    "Budgeting", "Forecasting", "Reporting", "Business Intelligence", "Data Governance"
]

PRODUCTS = [
    f"Product-{chr(65+i//26)}{i%26+1}" for i in range(200)
]

VALUE_STREAMS = [
    "Customer Acquisition", "Customer Retention", "Product Development",
    "Operations Excellence", "Digital Transformation", "Supply Chain Optimization",
    "Market Expansion", "Innovation", "Cost Reduction", "Quality Improvement",
    "Revenue Growth", "Process Automation", "Data Analytics", "Customer Experience",
    "Employee Engagement", "Sustainability", "Risk Mitigation", "Compliance",
    "Brand Building", "Partnership Development"
]

CURRENCIES = ["USD", "EUR", "GBP", "JPY", "AUD", "CAD", "CHF", "CNY"]
TRANSACTION_TYPES = ["Budget", "Actual", "Forecast", "Planning", "Reforecast", "Adjustment"]
STATUSES = ["Draft", "Submitted", "Approved", "Rejected", "Posted", "Cancelled"]
REGIONS = ["North America", "Europe", "Asia Pacific", "Latin America", "Middle East", "Africa"]
BUSINESS_UNITS = ["Corporate", "Retail", "Manufacturing", "Services", "Wholesale", "Digital"]

def create_directories():
    """Create output directory structure"""
    dirs = [
        f"{OUTPUT_DIR}/employee_transactions_csv",
        f"{OUTPUT_DIR}/actuals_history_parquet",
        f"{OUTPUT_DIR}/planning_submissions_json",
        f"{OUTPUT_DIR}/vendor_invoices_excel",
        f"{OUTPUT_DIR}/project_budgets_xml",
        f"{OUTPUT_DIR}/email_requests_unstructured",
        f"{OUTPUT_DIR}/audit_logs_json",
        f"{OUTPUT_DIR}/forecast_models_excel"
    ]
    for d in dirs:
        os.makedirs(d, exist_ok=True)
    print("✓ Created directory structure")

def generate_employee_transactions_csv(num_files=20, rows_per_file=1000000):
    """Generate Employee Transactions - CSV Format (20M rows)"""
    print(f"\n📄 Generating Employee Transactions (CSV) - {num_files}M rows...")
    
    for file_idx in tqdm(range(num_files), desc="CSV Files"):
        data = []
        for chunk in range(rows_per_file // CHUNK_SIZE):
            chunk_data = {
                'TransactionID': range(file_idx * rows_per_file + chunk * CHUNK_SIZE + 1,
                                      file_idx * rows_per_file + (chunk + 1) * CHUNK_SIZE + 1),
                'EmployeeID': np.random.randint(1000, 6000, CHUNK_SIZE),
                'DepartmentID': np.random.choice(range(1, 51), CHUNK_SIZE),
                'Department': np.random.choice(DEPARTMENTS, CHUNK_SIZE),
                'ProductID': np.random.choice(range(1, 201), CHUNK_SIZE),
                'ValueStreamID': np.random.choice(range(1, 21), CHUNK_SIZE),
                'TransactionDate': [fake.date_between(start_date='-5y', end_date='today') for _ in range(CHUNK_SIZE)],
                'FiscalYear': np.random.choice([2020, 2021, 2022, 2023, 2024, 2025, 2026], CHUNK_SIZE),
                'FiscalPeriod': np.random.randint(1, 13, CHUNK_SIZE),
                'Amount': np.round(np.random.lognormal(8, 2, CHUNK_SIZE), 2),
                'Currency': np.random.choice(CURRENCIES, CHUNK_SIZE, p=[0.5, 0.2, 0.1, 0.05, 0.05, 0.04, 0.03, 0.03]),
                'TransactionType': np.random.choice(TRANSACTION_TYPES, CHUNK_SIZE),
                'Status': np.random.choice(STATUSES, CHUNK_SIZE),
                'CreatedBy': [fake.email() for _ in range(CHUNK_SIZE)],
                'Comments': [fake.sentence() if random.random() < 0.3 else "" for _ in range(CHUNK_SIZE)]
            }
            df_chunk = pd.DataFrame(chunk_data)
            data.append(df_chunk)
        
        df = pd.concat(data, ignore_index=True)
        filename = f"{OUTPUT_DIR}/employee_transactions_csv/emp_trans_part_{file_idx+1:03d}.csv"
        df.to_csv(filename, index=False)

def generate_actuals_history_parquet(num_files=30, rows_per_file=1000000):
    """Generate Budget Actuals History - Parquet Format (30M rows)"""
    print(f"\n📦 Generating Budget Actuals (Parquet) - {num_files}M rows...")
    
    for file_idx in tqdm(range(num_files), desc="Parquet Files"):
        data = []
        for chunk in range(rows_per_file // CHUNK_SIZE):
            budget_amounts = np.round(np.random.lognormal(10, 1.5, CHUNK_SIZE), 2)
            variance_pct = np.random.normal(0, 0.15, CHUNK_SIZE)
            actual_amounts = np.round(budget_amounts * (1 + variance_pct), 2)
            
            chunk_data = {
                'ActualID': range(file_idx * rows_per_file + chunk * CHUNK_SIZE + 1,
                                 file_idx * rows_per_file + (chunk + 1) * CHUNK_SIZE + 1),
                'FiscalYear': np.random.choice([2020, 2021, 2022, 2023, 2024, 2025], CHUNK_SIZE),
                'FiscalPeriod': np.random.randint(1, 13, CHUNK_SIZE),
                'DepartmentID': np.random.choice(range(1, 51), CHUNK_SIZE),
                'Department': np.random.choice(DEPARTMENTS, CHUNK_SIZE),
                'CostCenterID': np.random.randint(1000, 3400, CHUNK_SIZE),
                'ProductID': np.random.choice(range(1, 201), CHUNK_SIZE),
                'Product': np.random.choice(PRODUCTS, CHUNK_SIZE),
                'ValueStreamID': np.random.choice(range(1, 21), CHUNK_SIZE),
                'ValueStream': np.random.choice(VALUE_STREAMS, CHUNK_SIZE),
                'GLAccount': np.random.choice([f"{i:06d}" for i in range(100000, 100100)], CHUNK_SIZE),
                'BudgetAmount': budget_amounts,
                'ActualAmount': actual_amounts,
                'Variance': np.round(actual_amounts - budget_amounts, 2),
                'VariancePercent': np.round(variance_pct * 100, 2),
                'Currency': np.random.choice(CURRENCIES[:3], CHUNK_SIZE, p=[0.7, 0.2, 0.1]),
                'PostingDate': [fake.date_between(start_date='-3y', end_date='today') for _ in range(CHUNK_SIZE)],
                'DocumentNumber': [f"DOC-{random.randint(100000, 999999)}" for _ in range(CHUNK_SIZE)],
                'Region': np.random.choice(REGIONS, CHUNK_SIZE),
                'BusinessUnit': np.random.choice(BUSINESS_UNITS, CHUNK_SIZE)
            }
            df_chunk = pd.DataFrame(chunk_data)
            data.append(df_chunk)
        
        df = pd.concat(data, ignore_index=True)
        filename = f"{OUTPUT_DIR}/actuals_history_parquet/actuals_part_{file_idx+1:03d}.parquet"
        df.to_parquet(filename, index=False, engine='pyarrow')

def generate_planning_submissions_json(num_files=15, rows_per_file=1000000):
    """Generate Planning Submissions - JSON Format (15M rows)"""
    print(f"\n📋 Generating Planning Submissions (JSON) - {num_files}M rows...")
    
    for file_idx in tqdm(range(num_files), desc="JSON Files"):
        submissions = []
        for i in range(rows_per_file):
            quantity = random.randint(10, 10000)
            rate = round(random.uniform(10, 500), 2)
            target = round(random.uniform(100000, 5000000), 2)
            planned = round(target * random.uniform(0.85, 1.15), 2)
            
            submission = {
                "submissionId": fake.uuid4(),
                "planVersion": random.choice(["PV0", "PV1", "PV2", "PV3"]),
                "fiscalYear": random.choice([2025, 2026, 2027]),
                "quarter": random.choice(["Q1", "Q2", "Q3", "Q4"]),
                "month": random.randint(1, 12),
                "department": {
                    "id": random.randint(1, 50),
                    "name": random.choice(DEPARTMENTS)
                },
                "product": {
                    "id": random.randint(1, 200),
                    "name": random.choice(PRODUCTS)
                },
                "valueStream": random.choice(VALUE_STREAMS),
                "amounts": {
                    "target": target,
                    "planned": planned,
                    "forecast": round(planned * random.uniform(0.9, 1.1), 2),
                    "currency": random.choice(["USD", "EUR", "GBP"])
                },
                "details": {
                    "quantity": quantity,
                    "rate": rate,
                    "calculatedAmount": round(quantity * rate, 2)
                },
                "workflow": {
                    "status": random.choice(STATUSES),
                    "submittedDate": fake.date_time_between(start_date='-1y', end_date='now').isoformat(),
                    "submittedBy": fake.email(),
                    "approvedDate": fake.date_time_this_year().isoformat() if random.random() < 0.6 else None,
                    "approvedBy": fake.email() if random.random() < 0.6 else None
                },
                "comments": [
                    {
                        "user": fake.name(),
                        "timestamp": fake.date_time_this_year().isoformat(),
                        "text": fake.sentence()
                    } for _ in range(random.randint(0, 3))
                ]
            }
            submissions.append(submission)
        
        filename = f"{OUTPUT_DIR}/planning_submissions_json/planning_part_{file_idx+1:03d}.json"
        with open(filename, 'w') as f:
            json.dump(submissions, f, indent=2)

def generate_vendor_invoices_excel(num_files=10, rows_per_file=500000):
    """Generate Vendor Invoices - Excel Format (5M rows total)"""
    print(f"\n📊 Generating Vendor Invoices (Excel) - {num_files * rows_per_file / 1000000}M rows...")
    
    for file_idx in tqdm(range(num_files), desc="Excel Files"):
        # Excel has row limit, so split into multiple sheets
        sheets = {}
        rows_remaining = rows_per_file
        sheet_num = 1
        
        while rows_remaining > 0:
            rows_this_sheet = min(100000, rows_remaining)  # Max 100K per sheet
            
            invoice_data = {
                'InvoiceID': [f"INV-{random.randint(100000, 999999)}" for _ in range(rows_this_sheet)],
                'VendorID': np.random.randint(1000, 5000, rows_this_sheet),
                'VendorName': [fake.company() for _ in range(rows_this_sheet)],
                'InvoiceDate': [fake.date_between(start_date='-2y', end_date='today') for _ in range(rows_this_sheet)],
                'DueDate': [fake.date_between(start_date='today', end_date='+90d') for _ in range(rows_this_sheet)],
                'InvoiceAmount': np.round(np.random.lognormal(9, 1.8, rows_this_sheet), 2),
                'PaidAmount': np.round(np.random.lognormal(9, 1.8, rows_this_sheet) * np.random.uniform(0, 1, rows_this_sheet), 2),
                'Currency': np.random.choice(CURRENCIES[:4], rows_this_sheet, p=[0.6, 0.2, 0.15, 0.05]),
                'PaymentStatus': np.random.choice(['Pending', 'Paid', 'Overdue', 'Cancelled'], rows_this_sheet, p=[0.3, 0.5, 0.15, 0.05]),
                'PaymentTerms': np.random.choice(['Net 30', 'Net 60', 'Net 90', 'Due on Receipt'], rows_this_sheet),
                'PurchaseOrder': [f"PO-{random.randint(10000, 99999)}" for _ in range(rows_this_sheet)],
                'Department': np.random.choice(DEPARTMENTS, rows_this_sheet),
                'GLAccount': np.random.choice([f"{i:06d}" for i in range(200000, 200050)], rows_this_sheet),
                'Description': [fake.catch_phrase() for _ in range(rows_this_sheet)]
            }
            
            sheets[f'Sheet{sheet_num}'] = pd.DataFrame(invoice_data)
            rows_remaining -= rows_this_sheet
            sheet_num += 1
        
        filename = f"{OUTPUT_DIR}/vendor_invoices_excel/vendor_invoices_part_{file_idx+1:03d}.xlsx"
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            for sheet_name, df in sheets.items():
                df.to_excel(writer, sheet_name=sheet_name, index=False)

def generate_project_budgets_xml(num_files=5, rows_per_file=200000):
    """Generate Project Budgets - XML Format (1M rows)"""
    print(f"\n🗂️ Generating Project Budgets (XML) - {num_files * rows_per_file / 1000000}M rows...")
    
    for file_idx in tqdm(range(num_files), desc="XML Files"):
        xml_content = '<?xml version="1.0" encoding="UTF-8"?>\n<ProjectBudgets>\n'
        
        for i in range(rows_per_file):
            budget_amount = round(random.uniform(50000, 5000000), 2)
            spent_amount = round(budget_amount * random.uniform(0, 1.2), 2)
            
            xml_content += f'  <Project>\n'
            xml_content += f'    <ProjectID>{fake.uuid4()}</ProjectID>\n'
            xml_content += f'    <ProjectName>{fake.catch_phrase()}</ProjectName>\n'
            xml_content += f'    <Department>{random.choice(DEPARTMENTS)}</Department>\n'
            xml_content += f'    <StartDate>{fake.date_between(start_date="-2y", end_date="today")}</StartDate>\n'
            xml_content += f'    <EndDate>{fake.date_between(start_date="today", end_date="+2y")}</EndDate>\n'
            xml_content += f'    <Budget>\n'
            xml_content += f'      <Total currency="{random.choice(CURRENCIES[:3])}">{budget_amount}</Total>\n'
            xml_content += f'      <Spent>{spent_amount}</Spent>\n'
            xml_content += f'      <Remaining>{round(budget_amount - spent_amount, 2)}</Remaining>\n'
            xml_content += f'    </Budget>\n'
            xml_content += f'    <Status>{random.choice(["Active", "Completed", "On Hold", "Cancelled"])}</Status>\n'
            xml_content += f'    <Owner>{fake.name()}</Owner>\n'
            xml_content += f'  </Project>\n'
        
        xml_content += '</ProjectBudgets>'
        
        filename = f"{OUTPUT_DIR}/project_budgets_xml/project_budgets_part_{file_idx+1:03d}.xml"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(xml_content)

def generate_email_requests_unstructured(num_files=10, rows_per_file=100000):
    """Generate Email Budget Requests - Unstructured Text Format (1M rows)"""
    print(f"\n📧 Generating Email Requests (Unstructured) - {num_files * rows_per_file / 1000000}M rows...")
    
    email_templates = [
        "Hi Team,\n\nI need budget approval for {amount} {currency} for {project}. This is for {department} department.\n\nProject details:\n- Start date: {start_date}\n- Expected completion: {end_date}\n- Justification: {justification}\n\nPlease approve at your earliest convenience.\n\nBest regards,\n{sender}",
        
        "Subject: Budget Request - {project}\n\nDear Finance Team,\n\nRequesting budget allocation of {amount} {currency}.\nDepartment: {department}\nPurpose: {justification}\nTimeline: {start_date} to {end_date}\n\nAttached supporting documents.\n\nThanks,\n{sender}",
        
        "BUDGET REQUEST\n\nProject: {project}\nAmount: {amount} {currency}\nDept: {department}\nStart: {start_date}\nEnd: {end_date}\n\nReason: {justification}\n\nContact: {sender}\nEmail: {email}",
        
        "Quick request - need {amount} {currency} for {project} in {department}. Timeline {start_date} to {end_date}. {justification}. Let me know if you need more info. - {sender}",
        
        "===BUDGET APPROVAL NEEDED===\n\nTO: Finance Committee\nFROM: {sender}\nDATE: {request_date}\n\nREQUESTED AMOUNT: {amount} {currency}\nPROJECT: {project}\nDEPARTMENT: {department}\n\nJUSTIFICATION:\n{justification}\n\nPROPOSED TIMELINE:\nStart: {start_date}\nEnd: {end_date}\n\nAPPROVAL URGENCY: {urgency}"
    ]
    
    for file_idx in tqdm(range(num_files), desc="Email Files"):
        filename = f"{OUTPUT_DIR}/email_requests_unstructured/email_requests_part_{file_idx+1:03d}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            for i in range(rows_per_file):
                template = random.choice(email_templates)
                email = template.format(
                    amount=f"{random.randint(10000, 500000):,}",
                    currency=random.choice(["USD", "EUR", "GBP"]),
                    project=fake.catch_phrase(),
                    department=random.choice(DEPARTMENTS),
                    start_date=fake.date_between(start_date='-1y', end_date='today'),
                    end_date=fake.date_between(start_date='today', end_date='+1y'),
                    justification=fake.paragraph(nb_sentences=3),
                    sender=fake.name(),
                    email=fake.email(),
                    request_date=fake.date_this_year(),
                    urgency=random.choice(["High", "Medium", "Low"])
                )
                f.write(email)
                f.write("\n\n" + "="*80 + "\n\n")

def generate_audit_logs_json(num_files=15, rows_per_file=1000000):
    """Generate Audit Logs - Nested JSON Format (15M rows)"""
    print(f"\n🔍 Generating Audit Logs (Nested JSON) - {num_files}M rows...")
    
    actions = ["CREATE", "UPDATE", "DELETE", "APPROVE", "REJECT", "SUBMIT", "CANCEL"]
    entities = ["Budget", "Forecast", "Plan", "Target", "Transaction", "Invoice", "Project"]
    
    for file_idx in tqdm(range(num_files), desc="Audit JSON Files"):
        logs = []
        for i in range(rows_per_file):
            old_value = round(random.uniform(10000, 500000), 2) if random.random() < 0.5 else None
            new_value = round(random.uniform(10000, 500000), 2) if old_value else round(random.uniform(10000, 500000), 2)
            
            log = {
                "logId": fake.uuid4(),
                "timestamp": fake.date_time_between(start_date='-1y', end_date='now').isoformat(),
                "user": {
                    "userId": random.randint(1000, 9999),
                    "email": fake.email(),
                    "name": fake.name(),
                    "role": random.choice(["Admin", "Manager", "Analyst", "User", "Approver"])
                },
                "action": random.choice(actions),
                "entity": {
                    "type": random.choice(entities),
                    "id": random.randint(100000, 999999),
                    "department": random.choice(DEPARTMENTS)
                },
                "changes": {
                    "field": random.choice(["Amount", "Status", "Owner", "Date", "Description"]),
                    "oldValue": old_value,
                    "newValue": new_value
                },
                "metadata": {
                    "ipAddress": fake.ipv4(),
                    "userAgent": fake.user_agent(),
                    "sessionId": fake.uuid4(),
                    "requestId": fake.uuid4()
                }
            }
            logs.append(log)
        
        filename = f"{OUTPUT_DIR}/audit_logs_json/audit_logs_part_{file_idx+1:03d}.json"
        with open(filename, 'w') as f:
            json.dump(logs, f, indent=2)

def generate_forecast_models_excel(num_files=8, rows_per_file=500000):
    """Generate Forecast Models - Excel with Formulas (4M rows)"""
    print(f"\n📈 Generating Forecast Models (Excel) - {num_files * rows_per_file / 1000000}M rows...")
    
    for file_idx in tqdm(range(num_files), desc="Forecast Excel Files"):
        rows_per_sheet = 50000  # Smaller for Excel performance
        num_sheets = rows_per_file // rows_per_sheet
        
        filename = f"{OUTPUT_DIR}/forecast_models_excel/forecast_models_part_{file_idx+1:03d}.xlsx"
        
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            for sheet_idx in range(num_sheets):
                forecast_data = {
                    'ForecastID': [f"FC-{random.randint(100000, 999999)}" for _ in range(rows_per_sheet)],
                    'FiscalYear': np.random.choice([2025, 2026, 2027], rows_per_sheet),
                    'Month': np.random.randint(1, 13, rows_per_sheet),
                    'Department': np.random.choice(DEPARTMENTS, rows_per_sheet),
                    'Product': np.random.choice(PRODUCTS, rows_per_sheet),
                    'BaselineAmount': np.round(np.random.lognormal(10, 1.5, rows_per_sheet), 2),
                    'GrowthRate': np.round(np.random.normal(0.05, 0.1, rows_per_sheet), 4),
                    'SeasonalityFactor': np.round(np.random.uniform(0.8, 1.2, rows_per_sheet), 2),
                    'RiskAdjustment': np.round(np.random.uniform(-0.1, 0.1, rows_per_sheet), 2),
                    'Currency': np.random.choice(CURRENCIES[:3], rows_per_sheet, p=[0.7, 0.2, 0.1]),
                    'ConfidenceLevel': np.random.choice(['High', 'Medium', 'Low'], rows_per_sheet, p=[0.3, 0.5, 0.2]),
                    'Model': np.random.choice(['Linear', 'Exponential', 'ARIMA', 'Prophet'], rows_per_sheet),
                    'CreatedDate': [fake.date_this_year() for _ in range(rows_per_sheet)]
                }
                
                df = pd.DataFrame(forecast_data)
                # Add calculated column (would be formula in real Excel)
                df['ForecastAmount'] = np.round(
                    df['BaselineAmount'] * (1 + df['GrowthRate']) * df['SeasonalityFactor'] * (1 + df['RiskAdjustment']),
                    2
                )
                
                df.to_excel(writer, sheet_name=f'Forecast_{sheet_idx+1}', index=False)

def generate_summary_stats():
    """Generate summary statistics"""
    print("\n" + "="*80)
    print("📊 GENERATION COMPLETE!")
    print("="*80)
    
    total_size = 0
    total_files = 0
    
    for root, dirs, files in os.walk(OUTPUT_DIR):
        for file in files:
            filepath = os.path.join(root, file)
            total_size += os.path.getsize(filepath)
            total_files += 1
    
    print(f"\n✅ Total Files Generated: {total_files}")
    print(f"✅ Total Data Size: {total_size / (1024**3):.2f} GB")
    print(f"✅ Output Directory: {OUTPUT_DIR}")
    
    print("\n📁 Breakdown by Format:")
    print(f"   - CSV (Employee Transactions): 20M rows")
    print(f"   - Parquet (Budget Actuals): 30M rows")
    print(f"   - JSON (Planning Submissions): 15M rows")
    print(f"   - Excel (Vendor Invoices): 5M rows")
    print(f"   - XML (Project Budgets): 1M rows")
    print(f"   - Unstructured Text (Email Requests): 1M rows")
    print(f"   - JSON (Audit Logs): 15M rows")
    print(f"   - Excel (Forecast Models): 4M rows")
    print(f"\n   🎯 TOTAL: 91 MILLION ROWS")
    
    print("\n" + "="*80)

def main():
    """Main execution"""
    print("="*80)
    print("🚀 EFPF Platform - 100M Row Data Generator")
    print("="*80)
    print("\nThis will generate ~90M+ rows across multiple formats:")
    print("  • CSV, Parquet, JSON, Excel, XML, Unstructured Text")
    print(f"\nEstimated time: 45-90 minutes")
    print(f"Estimated size: 8-15 GB")
    print("="*80)
    
    start_time = datetime.now()
    
    # Create directories
    create_directories()
    
    # Generate data in various formats
    generate_employee_transactions_csv(num_files=20)           # 20M rows - CSV
    generate_actuals_history_parquet(num_files=30)            # 30M rows - Parquet
    generate_planning_submissions_json(num_files=15)          # 15M rows - JSON
    generate_vendor_invoices_excel(num_files=10)              # 5M rows - Excel
    generate_project_budgets_xml(num_files=5)                 # 1M rows - XML
    generate_email_requests_unstructured(num_files=10)        # 1M rows - Text
    generate_audit_logs_json(num_files=15)                    # 15M rows - JSON
    generate_forecast_models_excel(num_files=8)               # 4M rows - Excel
    
    # Summary
    end_time = datetime.now()
    elapsed = end_time - start_time
    
    generate_summary_stats()
    
    print(f"\n⏱️  Time Elapsed: {elapsed}")
    print(f"⚡ Average Speed: {91000000 / elapsed.total_seconds():.0f} rows/second")
    print("\n✨ Data generation complete! Ready for ingestion.")
    print("="*80)

if __name__ == "__main__":
    main()
