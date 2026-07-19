# EFPF Platform - Architecture Diagrams

## 1. High-Level System Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                          USER INTERFACE LAYER                        │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐  │
│  │   Power BI       │  │   Web Portal     │  │   Excel Add-in   │  │
│  │   Dashboards     │  │   (Future)       │  │   (Import/Export)│  │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘  │
└─────────────────────────────────────────────────────────────────────┘
                                  ↓
┌─────────────────────────────────────────────────────────────────────┐
│                        SEMANTIC LAYER                                │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │         Power BI Semantic Model (Star Schema)                  │ │
│  │  Dim: Department, Product, ValueStream, Currency, Time         │ │
│  │  Fact: Target, Planning, Forecast                              │ │
│  └────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────┘
                                  ↓
┌─────────────────────────────────────────────────────────────────────┐
│                     PROCESSING & LOGIC LAYER                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────────┐  │
│  │ Azure        │  │  Validation  │  │   Hierarchy Sync         │  │
│  │ Databricks   │  │  Engine      │  │   Engine                 │  │
│  │ (PySpark)    │  │  (Python)    │  │   (PySpark + SQL)        │  │
│  └──────────────┘  └──────────────┘  └──────────────────────────┘  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────────┐  │
│  │  Forecast    │  │   Audit      │  │   Snapshot               │  │
│  │  Engine      │  │   Logger     │  │   Manager                │  │
│  │  (Python)    │  │   (SQL)      │  │   (PySpark)              │  │
│  └──────────────┘  └──────────────┘  └──────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────┘
                                  ↓
┌─────────────────────────────────────────────────────────────────────┐
│                    DATABASE LAYER (SQL Server)                       │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │                SQL Server 2019+ (On-Premise/Azure)             │ │
│  │              Managed via SQL Server Management Studio          │ │
│  └────────────────────────────────────────────────────────────────┘ │
│  ┌──────────────────┐  ┌──────────────────┐  ┌─────────────────┐  │
│  │ Master Data      │  │  Transactional   │  │   Audit &       │  │
│  │ Tables           │  │  Tables          │  │   Snapshot      │  │
│  │ • Department     │  │ • TargetSetting  │  │ • AuditLog      │  │
│  │ • Product        │  │ • Planning       │  │ • Snapshot      │  │
│  │ • ValueStream    │  │ • Forecasting    │  │ • HierarchySnap │  │
│  │ • Application    │  │ • PlanVersion    │  │ • ValidationLog │  │
│  └──────────────────┘  └──────────────────┘  └─────────────────┘  │
└─────────────────────────────────────────────────────────────────────┘
                                  ↓
┌─────────────────────────────────────────────────────────────────────┐
│                      INTEGRATION LAYER                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────────┐  │
│  │   HR System  │  │  ERP System  │  │  Product Catalog         │  │
│  │   (Workday)  │  │   (SAP)      │  │  (Salesforce)            │  │
│  │   REST API   │  │   RFC/DB     │  │   REST API               │  │
│  └──────────────┘  └──────────────┘  └──────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────┘
```

## 2. Database Schema Architecture (SQL Server)

```
┌─────────────────────────────────────────────────────────────────────┐
│                        MASTER DATA SCHEMA                            │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐        │
│  │  Department    │  │   Product      │  │  ValueStream   │        │
│  ├────────────────┤  ├────────────────┤  ├────────────────┤        │
│  │ DeptID (PK)    │  │ ProductID (PK) │  │ VSID (PK)      │        │
│  │ Name           │  │ Name           │  │ Name           │        │
│  │ Description    │  │ Description    │  │ PortfolioID    │        │
│  │ IsActive       │  │ IsActive       │  │ IsActive       │        │
│  └────────────────┘  └────────────────┘  └────────────────┘        │
│                                                                       │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐        │
│  │  Application   │  │ InternalOrder  │  │   Currency     │        │
│  ├────────────────┤  ├────────────────┤  ├────────────────┤        │
│  │ AppID (PK)     │  │ IOID (PK)      │  │ CurrencyID(PK) │        │
│  │ Name           │  │ Code           │  │ Code           │        │
│  │ Description    │  │ Description    │  │ Name           │        │
│  │ IsActive       │  │ IsActive       │  │ Symbol         │        │
│  └────────────────┘  └────────────────┘  └────────────────┘        │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                      TRANSACTIONAL SCHEMA                            │
│                                                                       │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │                      PlanVersion                            │     │
│  ├────────────────────────────────────────────────────────────┤     │
│  │ VersionID (PK) │ VersionName │ Status │ IsBaseline        │     │
│  │ CreatedDate    │ CreatedBy   │ ModifiedDate │ ModifiedBy  │     │
│  └────────────────────────────────────────────────────────────┘     │
│                           ↓                                          │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │                    TargetSetting                            │     │
│  ├────────────────────────────────────────────────────────────┤     │
│  │ TargetID (PK)         │ PlanVersionID (FK)                 │     │
│  │ DepartmentID (FK)     │ ValueStreamID (FK)                 │     │
│  │ ProductID (FK)        │ FiscalYear                         │     │
│  │ TargetAmount          │ CurrencyID (FK)                    │     │
│  │ RowVersion            │ CreatedDate │ CreatedBy            │     │
│  │ UNIQUE: (PlanVersionID, DepartmentID, ValueStreamID,       │     │
│  │         ProductID, FiscalYear)  ← Composite Key            │     │
│  └────────────────────────────────────────────────────────────┘     │
│                           ↓                                          │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │                       Planning                              │     │
│  ├────────────────────────────────────────────────────────────┤     │
│  │ PlanningID (PK)       │ PlanVersionID (FK)                 │     │
│  │ DepartmentID (FK)     │ ValueStreamID (FK)                 │     │
│  │ ProductID (FK)        │ ApplicationID (FK)                 │     │
│  │ InternalOrderID (FK)  │ FiscalYear                         │     │
│  │ Quantity              │ Rate                               │     │
│  │ Amount (Computed: Quantity × Rate)                         │     │
│  │ CurrencyID (FK)       │ RowVersion                         │     │
│  └────────────────────────────────────────────────────────────┘     │
│                           ↓                                          │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │                     Forecasting                             │     │
│  ├────────────────────────────────────────────────────────────┤     │
│  │ ForecastID (PK)       │ SourcePlanVersionID (FK) ← Lineage │     │
│  │ DepartmentID (FK)     │ ValueStreamID (FK)                 │     │
│  │ ProductID (FK)        │ ApplicationID (FK)                 │     │
│  │ InternalOrderID (FK)  │ FiscalYear                         │     │
│  │ OriginalAmount        │ GrowthPercentage                   │     │
│  │ ForecastAmount (Computed: OriginalAmount × (1 + Growth%))  │     │
│  │ IsManualOverride      │ ManualAmount                       │     │
│  └────────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                   AUDIT & SNAPSHOT SCHEMA                            │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │                      AuditLog                               │     │
│  ├────────────────────────────────────────────────────────────┤     │
│  │ AuditID (PK, BIGINT)  │ TableName                          │     │
│  │ RecordID              │ ChangeType (INSERT/UPDATE/DELETE)  │     │
│  │ OldRowJSON            │ NewRowJSON                         │     │
│  │ ChangeDate            │ ChangedBy │ ChangeReason           │     │
│  └────────────────────────────────────────────────────────────┘     │
│                                                                       │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │                   HierarchySnapshot                         │     │
│  ├────────────────────────────────────────────────────────────┤     │
│  │ SnapshotID (PK)       │ SnapshotDate                       │     │
│  │ SnapshotType          │ ProductID                          │     │
│  │ ProductName           │ ValueStreamID                      │     │
│  │ ValueStreamName       │ PortfolioID                        │     │
│  │ PortfolioName         │ IsActive                           │     │
│  └────────────────────────────────────────────────────────────┘     │
│                                                                       │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │                    ValidationRule                           │     │
│  ├────────────────────────────────────────────────────────────┤     │
│  │ RuleID (PK)           │ RuleName                           │     │
│  │ RuleType              │ Severity                           │     │
│  │ QuerySQL              │ Threshold                          │     │
│  │ IsActive              │ CreatedDate                        │     │
│  └────────────────────────────────────────────────────────────┘     │
│                           ↓                                          │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │                  ValidationResult                           │     │
│  ├────────────────────────────────────────────────────────────┤     │
│  │ ResultID (PK, BIGINT) │ RuleID (FK)                        │     │
│  │ ExecutionDate         │ Status (Pass/Fail/Warning)         │     │
│  │ ExpectedValue         │ ActualValue │ Variance             │     │
│  │ Details (NVARCHAR)                                          │     │
│  └────────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────────┘
```

## 3. Data Flow Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│                    STEP 1: MASTER DATA INGESTION                 │
└──────────────────────────────────────────────────────────────────┘
    HR System → Databricks → SQL Server (SSMS)
    ERP System → Databricks → SQL Server (SSMS)
    Product Catalog → Databricks → SQL Server (SSMS)
                         ↓
    Master Data Tables Populated (Department, Product, VS, etc.)

┌──────────────────────────────────────────────────────────────────┐
│                    STEP 2: TARGET SETTING                        │
└──────────────────────────────────────────────────────────────────┘
    Business Heads → SQL Server (via SSMS or Python script)
                         ↓
    TargetSetting table populated
                         ↓
    Validation Engine checks composite key uniqueness
                         ↓
    Audit Logger captures all inserts

┌──────────────────────────────────────────────────────────────────┐
│                    STEP 3: DETAILED PLANNING                     │
└──────────────────────────────────────────────────────────────────┘
    Finance Analysts → Excel → Python/Databricks → SQL Server
                         ↓
    Planning table populated (finer granularity)
                         ↓
    Validation: Planning aggregates match Targets
                         ↓
    Audit Logger captures all changes

┌──────────────────────────────────────────────────────────────────┐
│                    STEP 4: PLAN SUBMISSION                       │
└──────────────────────────────────────────────────────────────────┘
    Analyst submits → Python validation script → SQL Server
                         ↓
    PlanVersion.Status = 'Submitted'
                         ↓
    Planning records locked (immutable)
                         ↓
    Notification to Manager

┌──────────────────────────────────────────────────────────────────┐
│                    STEP 5: FORECASTING                           │
└──────────────────────────────────────────────────────────────────┘
    Submitted Plan → Forecast Engine (Python) → SQL Server
                         ↓
    Copy Planning → Apply Growth% → Store Forecasting
                         ↓
    Maintain lineage (SourcePlanVersionID)
                         ↓
    Variance analysis available

┌──────────────────────────────────────────────────────────────────┐
│                    STEP 6: HIERARCHY SYNC                        │
└──────────────────────────────────────────────────────────────────┘
    Hierarchy Change Detected → Snapshot (Before)
                         ↓
    Databricks: Compare snapshots, detect movements
                         ↓
    Validate: No duplicate composite keys
                         ↓
    SQL Server: MERGE operations on TargetSetting
                         ↓
    Validate: Financial totals preserved
                         ↓
    Snapshot (After) + Audit trail

┌──────────────────────────────────────────────────────────────────┐
│                    STEP 7: REPORTING                             │
└──────────────────────────────────────────────────────────────────┘
    SQL Server → Power BI Semantic Model (Star Schema)
                         ↓
    Dimension Tables (Dim_Department, Dim_Product, etc.)
    Fact Tables (Fact_Target, Fact_Planning, Fact_Forecast)
                         ↓
    Power BI Dashboards (Real-time refresh <5 sec)
                         ↓
    Users: View, Filter, Drill-down, Export
```

## 4. Hierarchy Sync Engine Flow

```
┌──────────────────────────────────────────────────────────────────┐
│                 HIERARCHY SYNC DETAILED FLOW                     │
└──────────────────────────────────────────────────────────────────┘

START
  │
  ▼
┌─────────────────────────────────────┐
│ 1. Trigger: Hierarchy Change        │
│    (Manual or Scheduled)            │
└─────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────┐
│ 2. Capture BEFORE Snapshot          │
│    (SQL: INSERT INTO                │
│     HierarchySnapshot)              │
└─────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────┐
│ 3. Load NEW Hierarchy Data          │
│    (From source system)             │
└─────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────┐
│ 4. Capture AFTER Snapshot           │
└─────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────┐
│ 5. Compare Snapshots (PySpark)      │
│    Detect:                          │
│    - Product movements              │
│    - Value Stream movements         │
│    - Triple-key changes             │
└─────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────┐
│ 6. Validate: Duplicate Check        │
│    Query: Find duplicate            │
│    composite keys in targets        │
└─────────────────────────────────────┘
  │
  ├─ Duplicates? ──YES──► BLOCK SYNC
  │                        │
  │                        ▼
  │                  ┌────────────────┐
  │                  │ Generate Error │
  │                  │ Report         │
  │                  └────────────────┘
  │                        │
  │                        ▼
  │                  ┌────────────────┐
  │                  │ Resolution     │
  │                  │ Workflow       │
  │                  └────────────────┘
  │
  NO
  │
  ▼
┌─────────────────────────────────────┐
│ 7. Execute Sync (SQL MERGE)         │
│    BEGIN TRANSACTION                │
│    MERGE TargetSetting              │
│    UPDATE targets for moved         │
│    products/value streams           │
└─────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────┐
│ 8. Validate Financial Totals        │
│    SUM(Before) = SUM(After)?        │
└─────────────────────────────────────┘
  │
  ├─ Match? ──NO──► ROLLBACK
  │                  │
  │                  ▼
  │            ┌─────────────┐
  │            │ Error Alert │
  │            └─────────────┘
  │
  YES
  │
  ▼
┌─────────────────────────────────────┐
│ 9. COMMIT TRANSACTION               │
│    Audit log all changes            │
└─────────────────────────────────────┘
  │
  ▼
END (Success)
```

## 5. Technology Stack Details

```
┌─────────────────────────────────────────────────────────────────────┐
│                         TECHNOLOGY STACK                             │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  DATABASE LAYER                                                      │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │ SQL Server 2019+ (Express/Standard/Enterprise)             │     │
│  │ • On-Premise or Azure SQL Database                         │     │
│  │ • Managed via SQL Server Management Studio (SSMS)          │     │
│  │ • T-SQL stored procedures, functions, triggers             │     │
│  │ • Indexes, partitions, constraints                         │     │
│  └────────────────────────────────────────────────────────────┘     │
│                                                                       │
│  DEVELOPMENT TOOLS                                                   │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │ SQL Server Management Studio (SSMS)                        │     │
│  │ • Database design and schema management                    │     │
│  │ • Query development and optimization                       │     │
│  │ • Stored procedure development                             │     │
│  │ • Performance monitoring and tuning                        │     │
│  │ • Backup and restore operations                            │     │
│  │ • Security and user management                             │     │
│  └────────────────────────────────────────────────────────────┘     │
│                                                                       │
│  PROCESSING LAYER                                                    │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │ Python 3.9+                                                │     │
│  │ • Core application logic                                   │     │
│  │ • Validation engine                                        │     │
│  │ • Forecast engine                                          │     │
│  │ • Data quality framework                                   │     │
│  │                                                            │     │
│  │ Libraries:                                                 │     │
│  │ • pyodbc (SQL Server connectivity)                         │     │
│  │ • pandas (data manipulation)                               │     │
│  │ • numpy (calculations)                                     │     │
│  │ • pytest (testing)                                         │     │
│  │ • logging (audit trails)                                   │     │
│  └────────────────────────────────────────────────────────────┘     │
│                                                                       │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │ Azure Databricks (Optional for scale)                     │     │
│  │ • PySpark for large-scale ETL                              │     │
│  │ • Hierarchy sync processing                                │     │
│  │ • Snapshot comparison                                      │     │
│  │ • Performance optimization at scale (10M+ records)         │     │
│  └────────────────────────────────────────────────────────────┘     │
│                                                                       │
│  REPORTING LAYER                                                     │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │ Power BI Desktop + Power BI Service                        │     │
│  │ • DirectQuery to SQL Server                                │     │
│  │ • Star schema semantic model                               │     │
│  │ • DAX measures and calculations                            │     │
│  │ • Interactive dashboards                                   │     │
│  │ • Row-level security                                       │     │
│  └────────────────────────────────────────────────────────────┘     │
│                                                                       │
│  VERSION CONTROL                                                     │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │ Git + GitHub                                               │     │
│  │ • SQL scripts versioned                                    │     │
│  │ • Python code versioned                                    │     │
│  │ • Documentation versioned                                  │     │
│  └────────────────────────────────────────────────────────────┘     │
│                                                                       │
│  TESTING                                                             │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │ pytest (Python unit tests)                                 │     │
│  │ tSQLt (SQL Server unit testing framework)                  │     │
│  │ Manual UAT via SSMS                                        │     │
│  └────────────────────────────────────────────────────────────┘     │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

## 6. Deployment Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                     DEVELOPMENT ENVIRONMENT                          │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │ Local SQL Server Express                                   │     │
│  │ • Developer laptop/desktop                                 │     │
│  │ • SSMS for database management                             │     │
│  │ • Python virtual environment                               │     │
│  │ • Git for version control                                  │     │
│  └────────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────────┘
                                  ↓
┌─────────────────────────────────────────────────────────────────────┐
│                      TEST/UAT ENVIRONMENT                            │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │ SQL Server Standard (Shared server or Azure SQL)           │     │
│  │ • Test data loaded                                         │     │
│  │ • UAT users access via SSMS or Python scripts              │     │
│  │ • Automated tests run here                                 │     │
│  └────────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────────┘
                                  ↓
┌─────────────────────────────────────────────────────────────────────┐
│                    PRODUCTION ENVIRONMENT                            │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │ SQL Server Enterprise or Azure SQL Database                │     │
│  │ • High availability (Always On)                            │     │
│  │ • Automated backups                                        │     │
│  │ • Monitoring and alerting                                  │     │
│  │ • SSMS for admin/support only                              │     │
│  │ • Users access via Python apps/Power BI                    │     │
│  └────────────────────────────────────────────────────────────┘     │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │ Azure Databricks (Production workloads)                    │     │
│  │ • Scheduled notebooks for ETL                              │     │
│  │ • Hierarchy sync execution                                 │     │
│  │ • Performance-critical processes                           │     │
│  └────────────────────────────────────────────────────────────┘     │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │ Power BI Service (Production dashboards)                   │     │
│  │ • Published semantic models                                │     │
│  │ • Scheduled refresh                                        │     │
│  │ • User access via web/mobile                               │     │
│  └────────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────────┘
```
