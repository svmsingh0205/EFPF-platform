# 🚀 SPRINT 1: Foundation + Bronze Layer

## Sprint Overview

**Duration:** Week 1 (5-7 days)  
**Time Commitment:** 15-20 hours  
**Difficulty:** Beginner to Intermediate  
**Phase:** Foundation + Data Ingestion

---

## 🎯 Sprint Goals

By the end of this sprint, you will have:

1. ✅ SQL Server + SSMS installed and configured
2. ✅ Python environment with required packages
3. ✅ Sample data generated (15 sources, 90M+ records)
4. ✅ Bronze database created with 15 tables
5. ✅ Data ingestion pipeline working
6. ✅ Git repository initialized with first commits

**Key Milestone:** All 15 data sources loaded into SQL Server Bronze tables

---

## 📋 Sprint Backlog (Tasks)

### Priority 1: Environment Setup (Day 1 - Monday)

**Task 1.1: Install SQL Server Express**
- Time: 60 minutes
- [ ] Download SQL Server Express 2019/2022
- [ ] Run installer (choose Basic installation)
- [ ] Note down server name (usually `localhost\SQLEXPRESS`)
- [ ] Verify installation by connecting

**Task 1.2: Install SQL Server Management Studio (SSMS)**
- Time: 30 minutes
- [ ] Download SSMS latest version
- [ ] Install SSMS
- [ ] Launch SSMS
- [ ] Connect to `localhost\SQLEXPRESS`
- [ ] Explore Object Explorer


**Task 1.3: Install Python 3.9+**
- Time: 30 minutes
- [ ] Download Python 3.9 or higher
- [ ] Install Python (check "Add to PATH")
- [ ] Verify: `python --version`
- [ ] Verify: `pip --version`

**Task 1.4: Install Required Python Packages**
- Time: 15 minutes
- [ ] Navigate to project folder
- [ ] Run: `pip install -r requirements.txt`
- [ ] Verify installations:
  ```bash
  python -c "import pandas; print('pandas OK')"
  python -c "import pyodbc; print('pyodbc OK')"
  python -c "import faker; print('faker OK')"
  ```

**Task 1.5: Install Git**
- Time: 15 minutes
- [ ] Download Git for Windows
- [ ] Install Git
- [ ] Configure:
  ```bash
  git config --global user.name "Your Name"
  git config --global user.email "your.email@example.com"
  ```

**Task 1.6: Install Power BI Desktop**
- Time: 15 minutes
- [ ] Download Power BI Desktop (free)
- [ ] Install (for Sprint 5, but good to have now)


---

### Priority 2: Data Generation (Day 1 - Monday)

**Task 1.7: Generate Sample Data**
- Time: 30 minutes
- [ ] Open terminal in project folder
- [ ] Run: `python generate_sample_data.py --medium`
- [ ] Wait for completion (3-5 minutes)
- [ ] Verify: `data/bronze/` folder has 15 subfolders
- [ ] Check file sizes

**Expected Output:**
```
✅ Employee Transactions - 100,000 rows
✅ Budget Actuals History - 100,000 rows
✅ Planning Submissions - 10,000 rows
✅ Employee Master - 5,000 rows
✅ Vendor Master - 1,000 rows (XML)
... (total 15 sources)
```

---

### Priority 3: Bronze Database Setup (Day 2 - Tuesday)

**Task 1.8: Create Bronze Database**
- Time: 30 minutes
- [ ] Open SSMS
- [ ] Connect to server
- [ ] Right-click "Databases" → New Database
- [ ] Name: `EFPF_Bronze`
- [ ] Click OK
- [ ] Verify database created


**Task 1.9: Create Bronze Schema (SQL Script)**
- Time: 60 minutes
- [ ] Create folder: `sql/bronze/`
- [ ] Create file: `01_create_bronze_tables.sql`
- [ ] Write CREATE TABLE statements for all 15 sources
- [ ] Execute script in SSMS
- [ ] Verify 15 tables created

**Example SQL (Employee Transactions):**
```sql
USE EFPF_Bronze;
GO

CREATE TABLE dbo.EmployeeTransactions_Raw (
    TransactionID INT,
    EmployeeID INT,
    DepartmentID INT,
    CostCenterID INT,
    InternalOrderID INT,
    TransactionDate DATE,
    TransactionType VARCHAR(50),
    Amount DECIMAL(18,2),
    Currency VARCHAR(3),
    FiscalYear INT,
    FiscalPeriod INT,
    DocumentNumber VARCHAR(50),
    VendorID INT,
    ProjectID INT,
    ActivityType VARCHAR(50),
    QuantityPosted DECIMAL(18,2),
    TaxAmount DECIMAL(18,2),
    -- Add remaining columns
    LoadDate DATETIME DEFAULT GETDATE(),
    SourceFileName VARCHAR(255)
);
```

