# 📊 Data Generation Configuration Guide

## Overview

This document explains the 100M row data generator that creates **realistic enterprise financial data** across **8 different formats**.

---

## 📦 Output Summary

### Total Data Generated: ~91 Million Rows

| Format | Source Type | Rows | Files | Use Case |
|--------|-------------|------|-------|----------|
| **CSV** | Employee Transactions | 20M | 20 | Raw transactional data |
| **Parquet** | Budget Actuals | 30M | 30 | Optimized analytics data |
| **JSON** | Planning Submissions | 15M | 15 | Structured API data |
| **Excel** | Vendor Invoices | 5M | 10 | Business user data |
| **XML** | Project Budgets | 1M | 5 | Legacy system data |
| **Text** | Email Requests | 1M | 10 | Unstructured data |
| **JSON** | Audit Logs | 15M | 15 | System logs |
| **Excel** | Forecast Models | 4M | 8 | BI/Analytics models |

**Total Size:** 8-15 GB  
**Total Files:** 113 files

---

## 🗂️ Data Schema Details

### 1. Employee Transactions (CSV) - 20M Rows

**File Pattern:** `employee_transactions_csv/emp_trans_part_XXX.csv`

**Schema:**
```
TransactionID       INT          Unique transaction identifier
EmployeeID          INT          Employee reference (1000-6000)
DepartmentID        INT          Department ID (1-50)
Department          VARCHAR      Department name
ProductID           INT          Product reference (1-200)
ValueStreamID       INT          Value stream (1-20)
TransactionDate     DATE         Transaction date (2020-2026)
FiscalYear          INT          Fiscal year
FiscalPeriod        INT          Month (1-12)
Amount              DECIMAL      Transaction amount (-50K to 500K)
Currency            VARCHAR(3)   USD, EUR, GBP, JPY, AUD, CAD, CHF, CNY
TransactionType     VARCHAR      Budget/Actual/Forecast/Planning
Status              VARCHAR      Draft/Submitted/Approved/Rejected
CreatedBy           VARCHAR      User email
Comments            TEXT         Optional comments (30% populated)
```

**Characteristics:**
- Log-normal distribution for amounts (realistic)
- 50% USD, 20% EUR, 10% GBP, 20% other currencies
- Date range: Past 5 years
- Status distribution reflects workflow stages

---

### 2. Budget Actuals History (Parquet) - 30M Rows

**File Pattern:** `actuals_history_parquet/actuals_part_XXX.parquet`

**Schema:**
```
ActualID            INT          Unique record ID
FiscalYear          INT          2020-2025
FiscalPeriod        INT          1-12
DepartmentID        INT          1-50
Department          VARCHAR      Department name
CostCenterID        INT          Cost center (1000-3400)
ProductID           INT          Product ID
Product             VARCHAR      Product name
ValueStreamID       INT          Value stream ID
ValueStream         VARCHAR      Value stream name
GLAccount           VARCHAR(6)   GL account number
BudgetAmount        DECIMAL      Planned budget
ActualAmount        DECIMAL      Actual spending (varies ±30% from budget)
Variance            DECIMAL      Actual - Budget
VariancePercent     DECIMAL      Percentage variance
Currency            VARCHAR(3)   USD/EUR/GBP
PostingDate         DATE         Posting date
DocumentNumber      VARCHAR      Document reference
Region              VARCHAR      Geographic region
BusinessUnit        VARCHAR      Business unit
```

**Characteristics:**
- Realistic variance: Actuals vary ±30% around budget
- Parquet format for efficient analytics
- Complete dimensional attributes
- Suitable for OLAP queries

---

### 3. Planning Submissions (JSON) - 15M Rows

**File Pattern:** `planning_submissions_json/planning_part_XXX.json`

**Structure:**
```json
{
  "submissionId": "uuid",
  "planVersion": "PV0/PV1/PV2/PV3",
  "fiscalYear": 2025-2027,
  "quarter": "Q1/Q2/Q3/Q4",
  "month": 1-12,
  "department": {
    "id": int,
    "name": string
  },
  "product": {
    "id": int,
    "name": string
  },
  "valueStream": string,
  "amounts": {
    "target": decimal,
    "planned": decimal (85-115% of target),
    "forecast": decimal (90-110% of planned),
    "currency": string
  },
  "details": {
    "quantity": int,
    "rate": decimal,
    "calculatedAmount": quantity × rate
  },
  "workflow": {
    "status": string,
    "submittedDate": ISO timestamp,
    "submittedBy": email,
    "approvedDate": ISO timestamp (60% populated),
    "approvedBy": email (60% populated)
  },
  "comments": [
    {
      "user": string,
      "timestamp": ISO,
      "text": string
    }
  ]
}
```

**Characteristics:**
- Nested JSON structure
- Future fiscal years (2025-2027)
- Workflow state tracking
- Approval chain history

---

### 4. Vendor Invoices (Excel) - 5M Rows

**File Pattern:** `vendor_invoices_excel/vendor_invoices_part_XXX.xlsx`

**Schema (Multiple Sheets):**
```
InvoiceID           VARCHAR      Invoice number
VendorID            INT          Vendor reference
VendorName          VARCHAR      Vendor company name
InvoiceDate         DATE         Invoice date
DueDate             DATE         Payment due date (+0 to +90 days)
InvoiceAmount       DECIMAL      Total invoice amount
PaidAmount          DECIMAL      Amount paid (0-100% of total)
Currency            VARCHAR(3)   USD/EUR/GBP/JPY
PaymentStatus       VARCHAR      Pending/Paid/Overdue/Cancelled
PaymentTerms        VARCHAR      Net 30/60/90/Due on Receipt
PurchaseOrder       VARCHAR      PO number
Department          VARCHAR      Requesting department
GLAccount           VARCHAR      GL account
Description         TEXT         Item description
```

**Characteristics:**
- Multiple sheets per file (Excel row limits)
- Realistic payment status distribution
- Payment terms variety
- Suitable for AP automation testing

---

### 5. Project Budgets (XML) - 1M Rows

**File Pattern:** `project_budgets_xml/project_budgets_part_XXX.xml`

**Structure:**
```xml
<?xml version="1.0" encoding="UTF-8"?>
<ProjectBudgets>
  <Project>
    <ProjectID>uuid</ProjectID>
    <ProjectName>string</ProjectName>
    <Department>string</Department>
    <StartDate>date</StartDate>
    <EndDate>date</EndDate>
    <Budget>
      <Total currency="USD">decimal</Total>
      <Spent>decimal</Spent>
      <Remaining>decimal</Remaining>
    </Budget>
    <Status>Active/Completed/On Hold/Cancelled</Status>
    <Owner>string</Owner>
  </Project>
</ProjectBudgets>
```

**Characteristics:**
- Legacy XML format
- Hierarchical structure
- Budget tracking (total/spent/remaining)
- Project lifecycle status

---

### 6. Email Budget Requests (Unstructured Text) - 1M Rows

**File Pattern:** `email_requests_unstructured/email_requests_part_XXX.txt`

**Format:**
Multiple email formats including:
- Formal business emails
- Quick informal requests
- Structured forms
- Mixed formatting

**Sample:**
```
Hi Team,

I need budget approval for $125,000 USD for Digital Transformation Initiative. 
This is for IT department.

Project details:
- Start date: 2025-03-15
- Expected completion: 2026-02-28
- Justification: Infrastructure upgrade to support cloud migration...

Please approve at your earliest convenience.

Best regards,
John Smith
```

**Characteristics:**
- Variable formatting (5 templates)
- Natural language
- Requires NLP/text extraction
- Real-world unstructured data challenge

---

### 7. Audit Logs (JSON) - 15M Rows

**File Pattern:** `audit_logs_json/audit_logs_part_XXX.json`

**Structure:**
```json
{
  "logId": "uuid",
  "timestamp": "ISO datetime",
  "user": {
    "userId": int,
    "email": string,
    "name": string,
    "role": "Admin/Manager/Analyst/User/Approver"
  },
  "action": "CREATE/UPDATE/DELETE/APPROVE/REJECT/SUBMIT/CANCEL",
  "entity": {
    "type": "Budget/Forecast/Plan/Target/Transaction/Invoice/Project",
    "id": int,
    "department": string
  },
  "changes": {
    "field": string,
    "oldValue": varies,
    "newValue": varies
  },
  "metadata": {
    "ipAddress": string,
    "userAgent": string,
    "sessionId": uuid,
    "requestId": uuid
  }
}
```

**Characteristics:**
- Complete audit trail
- OLD/NEW value tracking
- User session metadata
- Suitable for compliance/security analysis

---

### 8. Forecast Models (Excel) - 4M Rows

**File Pattern:** `forecast_models_excel/forecast_models_part_XXX.xlsx`

**Schema:**
```
ForecastID          VARCHAR      Forecast identifier
FiscalYear          INT          2025-2027
Month               INT          1-12
Department          VARCHAR      Department name
Product             VARCHAR      Product name
BaselineAmount      DECIMAL      Starting amount
GrowthRate          DECIMAL      Expected growth rate (-50% to +100%)
SeasonalityFactor   DECIMAL      Seasonal adjustment (0.8-1.2)
RiskAdjustment      DECIMAL      Risk factor (-10% to +10%)
ForecastAmount      DECIMAL      Calculated forecast
Currency            VARCHAR(3)   USD/EUR/GBP
ConfidenceLevel     VARCHAR      High/Medium/Low
Model               VARCHAR      Linear/Exponential/ARIMA/Prophet
CreatedDate         DATE         Model creation date
```

**Formula:**
```
ForecastAmount = BaselineAmount × (1 + GrowthRate) × SeasonalityFactor × (1 + RiskAdjustment)
```

**Characteristics:**
- Multiple forecasting models
- Confidence levels
- Seasonal adjustments
- Suitable for ML/AI training

---

## 🎯 Use Cases by Format

### CSV (20M rows)
- **Best for:** Bulk data loading, SQL imports, ETL testing
- **Tools:** SQL Server BULK INSERT, Python pandas, Apache Spark
- **Size:** ~3-4 GB

### Parquet (30M rows)
- **Best for:** Big data analytics, data lake storage
- **Tools:** PySpark, Azure Databricks, AWS Athena, Presto
- **Size:** ~2-3 GB (compressed)

### JSON (30M rows total)
- **Best for:** NoSQL databases, API testing, document stores
- **Tools:** MongoDB, Elasticsearch, Azure Cosmos DB
- **Size:** ~4-6 GB

### Excel (9M rows total)
- **Best for:** Business user workflows, manual testing, validation
- **Tools:** Power BI, Excel, Tableau
- **Size:** ~1-2 GB

### XML (1M rows)
- **Best for:** Legacy system integration, SOAP APIs
- **Tools:** XML parsers, XSLT, SSIS XML Source
- **Size:** ~500 MB

### Unstructured Text (1M rows)
- **Best for:** NLP, text mining, AI/ML training
- **Tools:** Azure Cognitive Services, spaCy, NLTK
- **Size:** ~200-300 MB

---

## 📈 Data Distribution Patterns

### Amount Distribution
- **Log-normal distribution** for realistic financial data
- Most transactions: $1K - $50K
- Some large transactions: $100K - $500K
- Rare outliers: $500K+

### Time Distribution
- Past 5 years for historical data
- Future 2 years for planning/forecasting
- Seasonal patterns in monthly data

### Currency Distribution
- USD: 50-70% (primary)
- EUR: 15-20%
- GBP: 10-15%
- Others: 5-10%

### Status Distribution
- Approved: 50%
- Submitted: 20%
- Draft: 15%
- Rejected: 10%
- Others: 5%

---

## 🔧 Performance Considerations

### Generation Speed
- **CSV:** ~500K rows/sec
- **Parquet:** ~400K rows/sec
- **JSON:** ~200K rows/sec
- **Excel:** ~100K rows/sec
- **XML:** ~150K rows/sec

### Memory Usage
- Processes in 100K row chunks
- Peak memory: ~2-4 GB
- Suitable for 8GB+ RAM systems

### Disk I/O
- Sequential writes
- No parallel file writes (safer)
- SSD recommended for faster generation

---

## 🎓 Testing Scenarios

This data supports testing:

1. **ETL Pipelines**
   - Multi-format ingestion
   - Data validation
   - Type conversions

2. **Data Quality**
   - Duplicate detection
   - Referential integrity
   - Business rule validation

3. **Performance**
   - Large dataset queries
   - Index optimization
   - Partitioning strategies

4. **Integration**
   - API data loading
   - Legacy system migration
   - Real-time streaming

5. **Analytics**
   - OLAP cube building
   - Dashboard performance
   - Report generation

6. **ML/AI**
   - Forecasting models
   - Anomaly detection
   - NLP on unstructured data

---

## 📝 Next Steps

1. **Generate Data:**
   ```bash
   python generate_100m_rows.py
   ```

2. **Verify Generation:**
   ```bash
   # Check file counts
   dir /s data\bronze\*.csv
   dir /s data\bronze\*.parquet
   dir /s data\bronze\*.json
   ```

3. **Load to SQL Server:**
   - See `QUICK_START_DATA.md`
   - Use BULK INSERT for CSV
   - Use Python for other formats

4. **Profile Data:**
   - Run data profiling notebooks
   - Validate schema
   - Check distributions

---

## 🆘 Troubleshooting

### Out of Memory
- Reduce CHUNK_SIZE from 100K to 50K
- Close other applications
- Reduce num_files parameter

### Slow Generation
- Check disk space (15GB+ needed)
- Use SSD instead of HDD
- Disable antivirus scanning temporarily

### Missing Dependencies
```bash
pip install pandas numpy faker pyarrow openpyxl tqdm
```

---

**Document Version:** 1.0  
**Created:** June 18, 2026  
**Total Rows:** 91 Million  
**Total Size:** 8-15 GB  
**Formats:** 8 (CSV, Parquet, JSON, Excel, XML, Text)
