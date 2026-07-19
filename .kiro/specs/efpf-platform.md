---
title: Enterprise Financial Planning & Forecasting Platform (EFPF)
version: 1.0.0
status: draft
created: 2026-06-18
learning_path: basics_to_principal
---

# Enterprise Financial Planning & Forecasting Platform (EFPF)

## Vision
Build a cloud-native financial planning platform that simulates real enterprise financial systems, designed as a progressive learning journey from foundational concepts to principal-level architecture.

## Learning Philosophy
This project teaches:
- Data Engineering fundamentals → Advanced patterns
- Basic CRUD → Complex sync engines
- Simple validations → Production-grade frameworks
- Single-user scenarios → Multi-user concurrent systems
- Happy paths → Edge cases and failure injection

---

## Requirements

### Phase 1: Foundation (Basics)
Build core data structures and simple operations.

#### REQ-1.1: Master Data Management - Basic Entities
**Priority:** P0  
**Complexity:** Basic  
**Learning Focus:** Schema design, primary keys, basic CRUD

**Description:**
Create foundational master data tables to support the platform.

**Entities to implement:**
- Department (ID, Name, Description, IsActive)
- Product (ID, Name, Description, IsActive)
- Value Stream (ID, Name, Description, IsActive)
- Application (ID, Name, Description, IsActive)
- Internal Order (ID, Code, Description, IsActive)
- Currency (ID, Code, Name, Symbol, IsActive)

**Acceptance Criteria:**
- [ ] All tables created with proper primary keys
- [ ] Basic INSERT, UPDATE, DELETE, SELECT operations work
- [ ] IsActive flag allows soft deletes
- [ ] Sample data loaded (10-20 rows per table)

**Test Data Scenarios:**
- Happy path: Create Department "Finance"
- Validation: Prevent duplicate IDs
- Soft delete: Mark Product as inactive

#### REQ-1.2: Plan Version Management - Basic Structure
**Priority:** P0  
**Complexity:** Basic  
**Learning Focus:** Enumerated types, status workflows

**Description:**
Implement plan version tracking with simple status management.

**Plan Versions:**
- PV0 (Live/Baseline)
- PV1 (Working Version 1)
- PV2 (Working Version 2)
- PV3 (Working Version 3)

**Status Flow:**
Draft → Submitted → Approved → Locked

**Acceptance Criteria:**
- [ ] PlanVersion table created (VersionID, VersionName, Status, CreatedDate, CreatedBy)
- [ ] Status transitions validated (can't skip from Draft to Locked)
- [ ] PV0 automatically created as baseline
- [ ] Each version has unique identifier

**Test Scenarios:**
- Create PV1 in Draft status
- Transition PV1: Draft → Submitted
- Prevent invalid transition: Draft → Locked directly

---

#### REQ-1.3: Target Setting - Simple Entry
**Priority:** P0  
**Complexity:** Basic  
**Learning Focus:** Composite keys, basic aggregation

**Description:**
Create target setting capability at Department + Value Stream + Product granularity.

**Schema:**
```
TargetSetting
- TargetID (PK)
- PlanVersionID (FK)
- DepartmentID (FK)
- ValueStreamID (FK)
- ProductID (FK)
- FiscalYear
- TargetAmount
- CurrencyID (FK)
- CreatedDate
- CreatedBy
```

**Acceptance Criteria:**
- [ ] Targets can be created for specific version
- [ ] Composite key (PlanVersion, Dept, VS, Product, FiscalYear) enforced
- [ ] Target amounts are positive decimals
- [ ] Currency properly linked
- [ ] Basic query: Sum targets by Department

**Test Scenarios:**
- Create target: Finance + Payments + Credit Card = $1,000,000 for 2026
- Query: Total targets for Finance department
- Validation: Prevent duplicate composite keys

#### REQ-1.4: Planning - Detailed Records
**Priority:** P0  
**Complexity:** Basic  
**Learning Focus:** Calculated fields, joins

**Description:**
Create detailed planning records at finer granularity than targets.

**Schema:**
```
Planning
- PlanningID (PK)
- PlanVersionID (FK)
- DepartmentID (FK)
- ValueStreamID (FK)
- ProductID (FK)
- ApplicationID (FK)
- InternalOrderID (FK)
- FiscalYear
- Quantity
- Rate
- Amount (calculated: Quantity × Rate)
- CurrencyID (FK)
- CreatedDate
- CreatedBy
```

**Acceptance Criteria:**
- [ ] Planning records created at Application + IO level
- [ ] Amount auto-calculated from Quantity × Rate
- [ ] Multiple planning records can roll up to one target
- [ ] Query: Aggregate planning by target dimensions

**Test Scenarios:**
- Create plan: 10 licenses × $100 = $1,000
- Update quantity: recalculate amount
- Query: Sum all plans for Finance + Payments + Credit Card

---

### Phase 2: Intermediate (Business Rules)
Add validation logic and business constraints.

#### REQ-2.1: Composite Key Uniqueness Validation
**Priority:** P0  
**Complexity:** Intermediate  
**Learning Focus:** Constraints, error handling

**Description:**
Enforce that VALUE_STREAM_ID + PRODUCT_ID combination is unique within a Plan Version for Target Setting.

**Business Rule (BR-5):**
COMPOSITE_KEY = VS_ID + PRODUCT_ID must be unique per version.

**Acceptance Criteria:**
- [ ] Database constraint or application validation enforced
- [ ] Clear error message when violation detected
- [ ] Validation runs before INSERT/UPDATE
- [ ] Query to detect existing duplicates

**Test Scenarios:**
- ✅ Create: Finance + Payments + Credit Card
- ✅ Create: Finance + Payments + Debit Card (different product)
- ❌ Create: Finance + Payments + Credit Card (duplicate - should fail)

**Edge Case:**
What if Application changes but VS + Product stays same?
Answer: Still valid - granularity is at VS + Product level only.

#### REQ-2.2: Plan Version Isolation
**Priority:** P0  
**Complexity:** Intermediate  
**Learning Focus:** Data isolation, access control

**Description:**
Ensure each plan version operates independently and PV0 is protected.

**Business Rules (BR-1, BR-2):**
- PV0 must never be modified accidentally
- Submitted plans are immutable

**Acceptance Criteria:**
- [ ] PV0 has special protection flag
- [ ] Cannot directly modify PV0 targets/plans
- [ ] Once status = 'Submitted', no updates allowed
- [ ] Version filter applied to all queries by default

**Test Scenarios:**
- ❌ Try to update PV0 target directly
- ✅ Create PV1, modify freely while Draft
- ❌ Change status to Submitted, then try to modify
- ✅ Query PV1 data without seeing PV0/PV2

#### REQ-2.3: Count Reconciliation Validation
**Priority:** P1  
**Complexity:** Intermediate  
**Learning Focus:** Data quality checks, aggregation

**Description:**
Validate that planning records properly aggregate to targets.

**Business Rule (BR-7):**
IO Count >= Target Count

**Validation Logic:**
```
Target Level: Dept + VS + Product (1 row expected)
Planning Level: Dept + VS + Product + App + IO (multiple rows)

Count(Distinct Planning.IO) >= Count(Distinct Targets) for same Dept+VS+Product
```

**Acceptance Criteria:**
- [ ] Validation query identifies mismatches
- [ ] Report shows: Target Key, Expected Count, Actual Count, Status
- [ ] Warning issued if counts don't reconcile
- [ ] Blocks plan submission if critical mismatch

**Test Scenarios:**
- Target: Finance + Payments + Credit Card = 1 target row
- Planning: 5 IO records for same combination
- Validation: ✅ Pass (5 >= 1)
- Edge: Target exists, zero planning records → ❌ Fail

#### REQ-2.4: Basic Forecasting
**Priority:** P1  
**Complexity:** Intermediate  
**Learning Focus:** Data transformation, business logic

**Description:**
Generate forecasts from submitted plans with growth factors.

**Business Rule (BR-3):**
Forecasts can only originate from submitted plans.

**Process:**
1. Select submitted plan (PV1)
2. Copy all planning records
3. Apply growth percentage
4. Store as forecast records

**Schema:**
```
Forecasting
- ForecastID (PK)
- SourcePlanVersionID (FK) -- lineage tracking
- DepartmentID, ValueStreamID, ProductID, ApplicationID, InternalOrderID
- FiscalYear
- OriginalAmount
- GrowthPercentage
- ForecastAmount (calculated: Original × (1 + Growth%))
- CurrencyID
- CreatedDate
```

**Acceptance Criteria:**
- [ ] Only 'Submitted' or 'Approved' plans can be forecasted
- [ ] Forecast preserves source lineage
- [ ] Growth % can be positive or negative
- [ ] Forecast amount recalculated when growth changes

**Test Scenarios:**
- Plan: $1,000 submitted
- Forecast: 10% growth → $1,100
- Update growth to 15% → recalculate to $1,150
- ❌ Try to forecast from Draft plan → block

---

### Phase 3: Advanced (Sync & Audit)
Implement hierarchy synchronization and audit trails.

#### REQ-3.1: Hierarchy Sync Engine - Product Movement
**Priority:** P0  
**Complexity:** Advanced  
**Learning Focus:** MERGE operations, snapshot comparison

**Description:**
Detect when a Product moves from one Value Stream to another and synchronize targets accordingly.

**Hard Scenario:**
```
Initial State:
Target: VS_A + Product_X = $1,000

Hierarchy Change:
Product_X moves to VS_B

Expected Result:
Option 1: Move target to VS_B + Product_X
Option 2: Create new target in VS_B, archive in VS_A
Option 3: Raise exception if VS_B + Product_X already exists
```

**Acceptance Criteria:**
- [ ] Snapshot of current hierarchy stored (T0)
- [ ] Snapshot of new hierarchy stored (T1)
- [ ] Delta identified: Product movements
- [ ] Sync strategy configurable (Move/Copy/Exception)
- [ ] Composite key uniqueness maintained
- [ ] Financial totals preserved (BR-8)

**Implementation Steps:**
1. Create HierarchySnapshot table
2. Detect changes: Compare T0 vs T1
3. Identify Product → VS mapping changes
4. Check if target exists in destination VS
5. Execute sync strategy
6. Validate: Sum(Before) = Sum(After)

**Test Scenarios:**
- ✅ Product moves, no conflict → relocate target
- ❌ Product moves, target exists → raise exception (BR-6)
- ✅ Product moves, accumulate amounts if business rule allows
- Validate: Total budget unchanged

#### REQ-3.2: Audit Trail - Change History
**Priority:** P1  
**Complexity:** Advanced  
**Learning Focus:** SCD Type 2, temporal data

**Description:**
Track all changes to targets and plans with OLD_ROW and NEW_ROW snapshots.

**Schema:**
```
AuditLog
- AuditID (PK)
- TableName (Target/Planning/Forecast)
- RecordID (FK to source table)
- ChangeType (INSERT/UPDATE/DELETE)
- OldRowJSON (full row before change)
- NewRowJSON (full row after change)
- ChangeDate
- ChangedBy
- ChangeReason
```

**Hard Scenario:**
User changes Product A → Product B → Product A within same day.
How many audit rows? 2
Can you reconstruct history? Yes, through JSON snapshots.

**Acceptance Criteria:**
- [ ] All target/plan changes logged automatically
- [ ] OLD_ROW captured before change
- [ ] NEW_ROW captured after change
- [ ] Query: Show history for specific target
- [ ] Reconstruct state at any point in time

**Test Scenarios:**
- Create target: $1,000 → Audit: INSERT (old=null, new=$1,000)
- Update to $1,500 → Audit: UPDATE (old=$1,000, new=$1,500)
- Delete → Audit: DELETE (old=$1,500, new=null)
- Query: Show all changes for Target_123

#### REQ-3.3: Snapshot Framework
**Priority:** P1  
**Complexity:** Advanced  
**Learning Focus:** Point-in-time recovery, versioning

**Description:**
Store complete snapshots of key tables at critical points.

**Snapshot Types:**
- Baseline: Initial load
- Daily: Automated daily snapshots
- Manual: User-triggered before major changes

**Tables to Snapshot:**
- TargetSetting
- Planning
- Forecasting
- Master data (Product, ValueStream, etc.)

**Schema:**
```
Snapshot
- SnapshotID (PK)
- SnapshotType (Baseline/Daily/Manual)
- SnapshotDate
- TableName
- RowCount
- TotalAmount (for financial tables)
- DataJSON (compressed full snapshot)
- CreatedBy
```

**Acceptance Criteria:**
- [ ] Baseline snapshot on initial load
- [ ] Daily snapshots scheduled automatically
- [ ] Manual snapshots on demand
- [ ] Compare snapshots: show differences
- [ ] Restore from snapshot capability

**Test Scenarios:**
- Baseline: 100 targets, $10M total
- Day 1: 105 targets, $10.5M total
- Compare: +5 targets, +$500K
- Restore: Revert to baseline

---

### Phase 4: Staff-Level (Complex Scenarios)
Handle edge cases and optimization.

#### REQ-4.1: Duplicate Composite Key Detection & Resolution
**Priority:** P0  
**Complexity:** Staff  
**Learning Focus:** Data quality, conflict resolution

**Description:**
Handle scenario where composite keys become non-unique due to data issues.

**Hard Scenario:**
```
Existing:
VS_A + Product_X = $1,000
VS_A + Product_X = $2,000 (duplicate created by accident)

Business Rule: Block all syncs until resolved (BR-6)
```

**Resolution Strategies:**
1. Merge: Sum amounts ($3,000)
2. Keep Latest: Delete older record
3. Manual Review: Flag for human decision
4. Split by Application: Add Application to composite key

**Acceptance Criteria:**
- [ ] Duplicate detection query
- [ ] Sync blocked if duplicates exist
- [ ] Resolution workflow implemented
- [ ] Audit trail of resolution
- [ ] Prevent future duplicates

**Test Scenarios:**
- Detect: 2 rows with same VS + Product
- Block: Sync attempt fails with clear error
- Resolve: Merge amounts
- Validate: Uniqueness restored
- Resume: Sync succeeds

#### REQ-4.2: Triple-Key Movement (Portfolio + VS + Product)
**Priority:** P1  
**Complexity:** Staff  
**Learning Focus:** Multi-dimensional changes, deterministic logic

**Description:**
Handle simultaneous changes across three hierarchy levels.

**Scenario:**
```
Before:
Portfolio_A → VS_A → Product_X

After:
Portfolio_B → VS_B → Product_Y

All three changed at once. How to map?
```

**Challenges:**
- No incremental mapping available
- Need deterministic matching logic
- Multiple products might be involved
- Must preserve financial totals

**Solution Design:**
Use intermediate mapping table:
```
TripleKeyMapping
- OldPortfolioID, OldVSID, OldProductID
- NewPortfolioID, NewVSID, NewProductID
- MappingConfidence (High/Medium/Low)
- MappingMethod (Automated/Manual)
```

**Acceptance Criteria:**
- [ ] Detect triple-key changes
- [ ] Build mapping table
- [ ] Apply mapping to targets/plans
- [ ] Flag low-confidence mappings for review
- [ ] Validate financial reconciliation
- [ ] Audit trail of all mappings

**Test Scenarios:**
- Simple: 1-to-1 mapping
- Complex: 1-to-many (product split)
- Complex: Many-to-1 (product merge)
- Edge: No clear mapping → manual review

#### REQ-4.3: Forecast Takeover Engine
**Priority:** P1  
**Complexity:** Staff  
**Learning Focus:** Override logic, delta processing

**Description:**
Handle scenarios where source plan changes after forecast created.

**Hard Scenario:**
```
T0: Plan submitted = $1,000
T1: Forecast created with 10% growth = $1,100
T2: Source plan revised to $900
T3: What happens to forecast?

Options:
A. Recalculate: $900 × 1.10 = $990
B. Preserve override: Keep $1,100 (user intent)
C. Hybrid: Flag for review, suggest $990, allow user to decide
```

**Business Decision Required:**
Document which approach and why.

**Acceptance Criteria:**
- [ ] Detect source plan changes
- [ ] Compare original vs revised amounts
- [ ] Apply business rule (A, B, or C)
- [ ] Log decision and reasoning
- [ ] Show variance report: Forecast vs Latest Plan
- [ ] Allow manual override capability

**Test Scenarios:**
- Plan $1,000 → Forecast $1,100 (10%) → Plan revised to $900
- Option A: Auto-recalc to $990
- Option B: Keep $1,100
- Report: Show $200 variance ($1,100 forecast vs $900 plan)

#### REQ-4.4: Validation Engine - Financial Reconciliation
**Priority:** P0  
**Complexity:** Staff  
**Learning Focus:** Multi-level validation, anomaly detection

**Description:**
Implement comprehensive validation beyond simple counts.

**Challenge Scenarios:**

**Scenario 1: Count Match, Total Mismatch**
```
Source: 100 rows, $10,000,000
Target: 100 rows, $9,500,000
Count validation: ✅ Pass
Amount validation: ❌ Fail ($500K missing)
```

**Scenario 2: Count Match, Amount Match, Hierarchy Mismatch**
```
Source: 100 rows, $10M, Dept A
Target: 100 rows, $10M, Dept B
Count: ✅, Amount: ✅, Hierarchy: ❌
```

**Validation Framework:**
```
ValidationRule
- RuleID
- RuleName
- RuleType (Count/Amount/Hierarchy/Referential)
- Severity (Critical/Warning/Info)
- Query (SQL to execute)
- Threshold (acceptable variance)
```

**Acceptance Criteria:**
- [ ] Multiple validation rules configurable
- [ ] Count validation
- [ ] Amount validation (sum, min, max, avg)
- [ ] Hierarchy validation (referential integrity)
- [ ] Variance threshold configurable
- [ ] Validation report generated
- [ ] Critical failures block progression

**Test Scenarios:**
- All validations pass → Allow submission
- Count mismatch → Block with error
- Amount within 1% → Warning only
- Hierarchy mismatch → Block
- Generate validation report with details

---

### Phase 5: Principal-Level (Architecture & Scale)
System design decisions and production readiness.

#### REQ-5.1: Granularity Change Migration
**Priority:** P1  
**Complexity:** Principal  
**Learning Focus:** Schema evolution, backward compatibility

**Description:**
Handle requirement change: Target granularity changes from VS + Product to VS + Product + Application.

**Challenge:**
```
Current: 1000 targets at VS + Product level
New: Need Application dimension
Historical data: No Application recorded

Migration Strategy?
```

**Solution Options:**

**Option A: Default Application**
- Create "Unassigned" application
- Migrate all old targets to use it
- Pros: Simple, backward compatible
- Cons: Less accurate

**Option B: Infer from Planning**
- If Planning has App data, aggregate targets per App
- Split existing target proportionally
- Pros: More accurate
- Cons: Complex logic

**Option C: Hybrid Schema**
- Keep old schema for historical versions
- New schema for new versions
- Use view to unify
- Pros: No data loss
- Cons: Query complexity

**Acceptance Criteria:**
- [ ] Migration strategy documented with tradeoffs
- [ ] Historical data preserved
- [ ] New targets use new granularity
- [ ] Queries work across old and new data
- [ ] Rollback plan exists
- [ ] Zero downtime migration

**Deliverables:**
- Architecture Decision Record (ADR)
- Migration script
- Rollback script
- Validation queries
- Performance impact analysis

#### REQ-5.2: Performance Optimization - 10M+ Records
**Priority:** P0  
**Complexity:** Principal  
**Learning Focus:** Spark optimization, partitioning

**Description:**
Optimize system to handle 10 million+ planning records with <15 min processing.

**Current State:**
- 10M planning records
- Full scan queries
- Notebook: 2 hours runtime
- Power BI refresh: 20 minutes

**Target State:**
- Notebook: <15 minutes
- Dashboard: <5 seconds refresh

**Optimization Strategies:**

1. **Partitioning**
```python
# Partition by FiscalYear and PlanVersionID
planning_df = spark.read.parquet("planning") \
    .repartition("FiscalYear", "PlanVersionID")
```

2. **Indexing**
```sql
CREATE INDEX idx_planning_composite 
ON Planning(PlanVersionID, DepartmentID, ValueStreamID, ProductID);
```

3. **Caching**
```python
# Cache frequently accessed master data
master_data.cache()
```

4. **Broadcast Joins**
```python
# Broadcast small dimension tables
planning.join(broadcast(department), "DepartmentID")
```

5. **Aggregation Tables**
```sql
-- Pre-aggregate for common queries
CREATE TABLE TargetSummary AS
SELECT PlanVersionID, DepartmentID, SUM(Amount)
FROM TargetSetting
GROUP BY PlanVersionID, DepartmentID;
```

**Acceptance Criteria:**
- [ ] Benchmark baseline performance
- [ ] Implement partitioning strategy
- [ ] Add indexes on hot paths
- [ ] Cache master data
- [ ] Use broadcast joins for dimensions
- [ ] Create aggregation tables
- [ ] Achieve <15 min processing
- [ ] Achieve <5 sec dashboard refresh
- [ ] Document optimization decisions

**Performance Testing:**
```
Test 1: Full scan query
- Before: 45 minutes
- After: 3 minutes
- Method: Partitioning + indexing

Test 2: Aggregation query
- Before: 20 minutes
- After: 30 seconds
- Method: Pre-aggregated summary tables

Test 3: Power BI refresh
- Before: 20 minutes
- After: 4 seconds
- Method: Star schema + aggregations
```

#### REQ-5.3: Zero-Downtime Hierarchy Sync
**Priority:** P1  
**Complexity:** Principal  
**Learning Focus:** Blue-green deployment, eventual consistency

**Description:**
Implement hierarchy sync without taking system offline.

**Challenge:**
- Users actively creating plans
- Hierarchy sync needs to update targets
- Cannot lock entire database
- Must maintain consistency

**Architecture Decision:**

**Option A: Read Replica Pattern**
```
1. Users write to primary DB
2. Sync operates on read replica
3. Swap replica to primary when complete
4. Short lock window (<1 sec)
```

**Option B: Shadow Table Pattern**
```
1. Sync writes to TargetSetting_New
2. Validate shadow table
3. Atomic swap: Rename tables
4. Archive old table
```

**Option C: Versioned Sync**
```
1. Sync creates new snapshot
2. Users see old version during sync
3. Complete sync writes new version
4. Switch version pointer
```

**Acceptance Criteria:**
- [ ] Architecture decision documented
- [ ] Implementation supports concurrent users
- [ ] Lock time <1 second
- [ ] Rollback capability
- [ ] Validation before commit
- [ ] Monitoring and alerts
- [ ] Load testing with concurrent users

**Load Test Scenarios:**
- 50 concurrent users editing plans
- Sync triggered
- Verify: No user sees errors
- Verify: All changes preserved
- Verify: Sync completes successfully

#### REQ-5.4: Transaction Management & Concurrency
**Priority:** P0  
**Complexity:** Principal  
**Learning Focus:** ACID properties, isolation levels, deadlocks

**Description:**
Handle complex transaction scenarios in multi-user environment.

**Challenge Scenario 1: Partial Failure**
```
Transaction: Update 10,000 planning records
Row 9,999: Constraint violation

Options:
A. Rollback all 10,000 → Safe but expensive
B. Commit 9,998 → Partial success, inconsistent
C. Retry failed row → Could loop infinitely
```

**Challenge Scenario 2: Concurrent Updates**
```
User A: Updates Target_123 Amount = $1,000 → $1,500
User B: Updates Target_123 Amount = $1,000 → $2,000
Both start at same time

Without locking:
- Lost update (A or B overwrites)
With locking:
- Deadlock possible
- Performance impact
```

**Implementation Strategy:**

**1. Transaction Wrapper**
```python
def execute_with_transaction(operations, rollback_on_error=True):
    conn = get_connection()
    try:
        conn.execute("BEGIN TRANSACTION")
        for op in operations:
            op.execute(conn)
        conn.execute("COMMIT")
        return {"status": "success"}
    except Exception as e:
        if rollback_on_error:
            conn.execute("ROLLBACK")
        return {"status": "failed", "error": str(e)}
```

**2. Isolation Level Strategy**
```sql
-- For reading reports (no locks needed)
SET TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;

-- For updating targets (prevent lost updates)
SET TRANSACTION ISOLATION LEVEL REPEATABLE READ;

-- For hierarchy sync (full consistency)
SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;
```

**3. Optimistic Locking**
```sql
-- Add version column
ALTER TABLE TargetSetting ADD RowVersion INT DEFAULT 1;

-- Update with version check
UPDATE TargetSetting
SET Amount = @NewAmount, RowVersion = RowVersion + 1
WHERE TargetID = @ID AND RowVersion = @ExpectedVersion;

-- If no rows updated → concurrent modification detected
```

**Acceptance Criteria:**
- [ ] Transaction wrapper implemented
- [ ] Configurable rollback behavior
- [ ] Isolation levels documented per scenario
- [ ] Optimistic locking for hot tables
- [ ] Deadlock detection and retry logic
- [ ] Transaction timeout configured
- [ ] Logging of all transaction outcomes

**Test Scenarios:**
- Partial failure: Rollback verified
- Concurrent update: Version mismatch detected
- Deadlock: Automatic retry succeeds
- Long transaction: Timeout triggers rollback
- Bulk update: Batching prevents lock escalation

#### REQ-5.5: Data Quality Framework - Fuzzy Matching
**Priority:** P1  
**Complexity:** Principal  
**Learning Focus:** String normalization, data cleansing

**Description:**
Handle inconsistent master data that creates false duplicates.

**Challenge:**
```
Product Names in source systems:
- "Credit Card"
- "credit card"
- "CREDIT CARD"
- "Credit  Card" (double space)
- "CreditCard"

Should these match? Business decision required.
```

**Data Quality Rules:**

**Rule 1: Normalization**
```python
def normalize_string(s):
    return s.strip().lower().replace("  ", " ").replace("-", "")

"Credit Card" → "credit card"
"credit  card" → "credit card"
"CREDIT-CARD" → "credit card"
```

**Rule 2: Fuzzy Matching**
```python
from fuzzywuzzy import fuzz

similarity = fuzz.ratio("Credit Card", "CreditCard")
# Returns: 91% match

if similarity > 85:
    flag_as_potential_duplicate()
```

**Rule 3: NULL Handling**
```
Values to consider equivalent:
- NULL
- "" (empty string)
- "N/A"
- "Unknown"
- "None"

Strategy: Map all to NULL_EQUIVALENT constant
```

**Implementation:**

```sql
-- Master Data Cleansing Table
CREATE TABLE DataQualityRules (
    RuleID INT PRIMARY KEY,
    TableName VARCHAR(100),
    ColumnName VARCHAR(100),
    RuleType VARCHAR(50), -- Normalize/FuzzyMatch/NullStandardize
    Pattern VARCHAR(500),
    Replacement VARCHAR(500),
    IsActive BIT
);

-- Apply cleansing
CREATE PROCEDURE ApplyDataQuality(@TableName VARCHAR(100))
AS
BEGIN
    -- Get all rules for table
    -- Apply transformations
    -- Log changes
    -- Flag potential duplicates
END;
```

**Acceptance Criteria:**
- [ ] Normalization rules configurable
- [ ] Fuzzy matching threshold configurable
- [ ] NULL standardization implemented
- [ ] Potential duplicates flagged, not auto-merged
- [ ] Human review workflow for matches >85% <100%
- [ ] Audit trail of all cleansing actions
- [ ] Performance: Process 1M records <5 minutes

**Test Scenarios:**
- "Credit Card" variants: All normalized
- 90% match: Flagged for review
- 100% match after normalization: Auto-merged
- NULL handling: All variants → NULL
- Audit: Show original → normalized values

---

## Design

### Technology Stack

**Database:** SQL Server 2019+ (Express/Standard/Enterprise) or Azure SQL Database  
**Database Management:** SQL Server Management Studio (SSMS)  
**Platform:** Microsoft Azure (optional) / Azure Databricks (optional for scale)  
**Processing:** Python 3.9+ with pyodbc; PySpark for large-scale ETL  
**Reporting:** Power BI Desktop + Power BI Service  
**Languages:** Python, T-SQL, DAX  
**Development Tools:** SSMS, VS Code, Jupyter Notebooks  
**Version Control:** Git + GitHub  
**Testing:** pytest (Python), tSQLt (SQL Server)

### Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Master Data Layer                        │
│  (Department, Product, ValueStream, Application, etc.)      │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                   Target Setting Layer                       │
│         (Dept + VS + Product granularity)                    │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                     Planning Layer                           │
│    (Dept + VS + Product + App + IO granularity)             │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                   Forecasting Layer                          │
│          (Derived from submitted plans)                      │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                     Reporting Layer                          │
│              (Power BI Semantic Models)                      │
└─────────────────────────────────────────────────────────────┘

         ┌──────────────────────────────────┐
         │   Cross-Cutting Concerns         │
         ├──────────────────────────────────┤
         │ • Audit Framework                │
         │ • Validation Engine              │
         │ • Hierarchy Sync Engine          │
         │ • Snapshot Framework             │
         │ • Transaction Management         │
         │ • Data Quality Framework         │
         └──────────────────────────────────┘
```

### Data Model - Core Tables

**1. PlanVersion**
```sql
CREATE TABLE PlanVersion (
    VersionID INT PRIMARY KEY IDENTITY(1,1),
    VersionName VARCHAR(50) NOT NULL, -- PV0, PV1, PV2, PV3
    Status VARCHAR(20) NOT NULL, -- Draft, Submitted, Approved, Locked
    IsBaseline BIT DEFAULT 0, -- PV0 special flag
    CreatedDate DATETIME DEFAULT GETDATE(),
    CreatedBy VARCHAR(100),
    ModifiedDate DATETIME,
    ModifiedBy VARCHAR(100)
);
```

**2. TargetSetting**
```sql
CREATE TABLE TargetSetting (
    TargetID INT PRIMARY KEY IDENTITY(1,1),
    PlanVersionID INT NOT NULL,
    DepartmentID INT NOT NULL,
    ValueStreamID INT NOT NULL,
    ProductID INT NOT NULL,
    FiscalYear INT NOT NULL,
    TargetAmount DECIMAL(18,2) NOT NULL,
    CurrencyID INT NOT NULL,
    CreatedDate DATETIME DEFAULT GETDATE(),
    CreatedBy VARCHAR(100),
    ModifiedDate DATETIME,
    ModifiedBy VARCHAR(100),
    RowVersion INT DEFAULT 1, -- Optimistic locking
    CONSTRAINT FK_Target_Version FOREIGN KEY (PlanVersionID) REFERENCES PlanVersion(VersionID),
    CONSTRAINT UQ_Target_CompositeKey UNIQUE (PlanVersionID, DepartmentID, ValueStreamID, ProductID, FiscalYear)
);
```

**3. Planning**
```sql
CREATE TABLE Planning (
    PlanningID INT PRIMARY KEY IDENTITY(1,1),
    PlanVersionID INT NOT NULL,
    DepartmentID INT NOT NULL,
    ValueStreamID INT NOT NULL,
    ProductID INT NOT NULL,
    ApplicationID INT NOT NULL,
    InternalOrderID INT NOT NULL,
    FiscalYear INT NOT NULL,
    Quantity DECIMAL(18,4),
    Rate DECIMAL(18,4),
    Amount AS (Quantity * Rate) PERSISTED, -- Calculated column
    CurrencyID INT NOT NULL,
    CreatedDate DATETIME DEFAULT GETDATE(),
    CreatedBy VARCHAR(100),
    ModifiedDate DATETIME,
    ModifiedBy VARCHAR(100),
    RowVersion INT DEFAULT 1
);

CREATE INDEX IX_Planning_Composite ON Planning(PlanVersionID, DepartmentID, ValueStreamID, ProductID);
CREATE INDEX IX_Planning_Year ON Planning(FiscalYear);
```

**4. Forecasting**
```sql
CREATE TABLE Forecasting (
    ForecastID INT PRIMARY KEY IDENTITY(1,1),
    SourcePlanVersionID INT NOT NULL, -- Lineage
    DepartmentID INT NOT NULL,
    ValueStreamID INT NOT NULL,
    ProductID INT NOT NULL,
    ApplicationID INT NOT NULL,
    InternalOrderID INT NOT NULL,
    FiscalYear INT NOT NULL,
    OriginalAmount DECIMAL(18,2) NOT NULL,
    GrowthPercentage DECIMAL(5,2) DEFAULT 0,
    ForecastAmount AS (OriginalAmount * (1 + GrowthPercentage/100)) PERSISTED,
    IsManualOverride BIT DEFAULT 0,
    ManualAmount DECIMAL(18,2),
    CurrencyID INT NOT NULL,
    CreatedDate DATETIME DEFAULT GETDATE(),
    CreatedBy VARCHAR(100),
    CONSTRAINT FK_Forecast_Version FOREIGN KEY (SourcePlanVersionID) REFERENCES PlanVersion(VersionID)
);
```

**5. AuditLog**
```sql
CREATE TABLE AuditLog (
    AuditID BIGINT PRIMARY KEY IDENTITY(1,1),
    TableName VARCHAR(100) NOT NULL,
    RecordID INT NOT NULL,
    ChangeType VARCHAR(20) NOT NULL, -- INSERT, UPDATE, DELETE
    OldRowJSON NVARCHAR(MAX),
    NewRowJSON NVARCHAR(MAX),
    ChangeDate DATETIME DEFAULT GETDATE(),
    ChangedBy VARCHAR(100),
    ChangeReason VARCHAR(500)
);

CREATE INDEX IX_Audit_Table_Record ON AuditLog(TableName, RecordID);
CREATE INDEX IX_Audit_Date ON AuditLog(ChangeDate);
```

**6. HierarchySnapshot**
```sql
CREATE TABLE HierarchySnapshot (
    SnapshotID INT PRIMARY KEY IDENTITY(1,1),
    SnapshotDate DATETIME NOT NULL,
    SnapshotType VARCHAR(50), -- Before/After sync
    ProductID INT,
    ProductName VARCHAR(200),
    ValueStreamID INT,
    ValueStreamName VARCHAR(200),
    PortfolioID INT,
    PortfolioName VARCHAR(200),
    IsActive BIT DEFAULT 1
);

CREATE INDEX IX_Snapshot_Date ON HierarchySnapshot(SnapshotDate);
```

**7. ValidationRule**
```sql
CREATE TABLE ValidationRule (
    RuleID INT PRIMARY KEY IDENTITY(1,1),
    RuleName VARCHAR(200) NOT NULL,
    RuleType VARCHAR(50) NOT NULL, -- Count, Amount, Hierarchy, Referential
    Severity VARCHAR(20) NOT NULL, -- Critical, Warning, Info
    QuerySQL NVARCHAR(MAX) NOT NULL,
    Threshold DECIMAL(10,4),
    IsActive BIT DEFAULT 1,
    CreatedDate DATETIME DEFAULT GETDATE()
);

CREATE TABLE ValidationResult (
    ResultID BIGINT PRIMARY KEY IDENTITY(1,1),
    RuleID INT NOT NULL,
    ExecutionDate DATETIME DEFAULT GETDATE(),
    Status VARCHAR(20), -- Pass, Fail, Warning
    ExpectedValue VARCHAR(500),
    ActualValue VARCHAR(500),
    Variance DECIMAL(18,4),
    Details NVARCHAR(MAX),
    CONSTRAINT FK_Result_Rule FOREIGN KEY (RuleID) REFERENCES ValidationRule(RuleID)
);
```

### Key Algorithms

#### Algorithm 1: Hierarchy Sync - Product Movement Detection

```python
def detect_product_movements(snapshot_before, snapshot_after):
    """
    Compare two hierarchy snapshots and identify product movements.
    
    Returns: List of movements with conflict detection
    """
    movements = []
    
    # Build lookup dictionaries
    before_map = {
        (row.ProductID): (row.ValueStreamID, row.PortfolioID)
        for row in snapshot_before
    }
    
    after_map = {
        (row.ProductID): (row.ValueStreamID, row.PortfolioID)
        for row in snapshot_after
    }
    
    # Detect changes
    for product_id in before_map.keys():
        if product_id in after_map:
            before_vs, before_portfolio = before_map[product_id]
            after_vs, after_portfolio = after_map[product_id]
            
            if before_vs != after_vs or before_portfolio != after_portfolio:
                movement = {
                    'ProductID': product_id,
                    'FromVS': before_vs,
                    'ToVS': after_vs,
                    'FromPortfolio': before_portfolio,
                    'ToPortfolio': after_portfolio,
                    'MovementType': classify_movement(before_vs, after_vs, before_portfolio, after_portfolio)
                }
                movements.append(movement)
    
    return movements

def classify_movement(before_vs, after_vs, before_portfolio, after_portfolio):
    """Classify the type of movement"""
    if before_vs != after_vs and before_portfolio != after_portfolio:
        return 'TRIPLE_KEY_MOVE'
    elif before_vs != after_vs:
        return 'VALUE_STREAM_MOVE'
    elif before_portfolio != after_portfolio:
        return 'PORTFOLIO_MOVE'
    else:
        return 'NO_MOVE'
```

#### Algorithm 2: Composite Key Duplicate Detection

```python
def detect_duplicate_composite_keys(plan_version_id):
    """
    Find duplicate VS + Product combinations in target setting.
    Returns duplicates with resolution suggestions.
    """
    query = """
    SELECT 
        ValueStreamID,
        ProductID,
        COUNT(*) as DuplicateCount,
        SUM(TargetAmount) as TotalAmount,
        STRING_AGG(CAST(TargetID AS VARCHAR), ',') as TargetIDs
    FROM TargetSetting
    WHERE PlanVersionID = ?
    GROUP BY ValueStreamID, ProductID
    HAVING COUNT(*) > 1
    """
    
    duplicates = execute_query(query, [plan_version_id])
    
    resolutions = []
    for dup in duplicates:
        resolution = {
            'CompositeKey': f"VS_{dup.ValueStreamID}_P_{dup.ProductID}",
            'DuplicateCount': dup.DuplicateCount,
            'SuggestedAction': 'MERGE' if dup.DuplicateCount == 2 else 'MANUAL_REVIEW',
            'MergedAmount': dup.TotalAmount,
            'AffectedTargetIDs': dup.TargetIDs.split(',')
        }
        resolutions.append(resolution)
    
    return resolutions

def resolve_duplicates(resolution_strategy, duplicates):
    """
    Apply resolution strategy to duplicates.
    
    Strategies:
    - MERGE: Sum amounts, keep most recent metadata
    - KEEP_LATEST: Delete older records
    - MANUAL: Flag for human review
    """
    if resolution_strategy == 'MERGE':
        for dup in duplicates:
            merge_target_records(dup['AffectedTargetIDs'], dup['MergedAmount'])
    elif resolution_strategy == 'KEEP_LATEST':
        for dup in duplicates:
            keep_latest_target(dup['AffectedTargetIDs'])
    elif resolution_strategy == 'MANUAL':
        flag_for_manual_review(duplicates)
```

#### Algorithm 3: Financial Reconciliation Validator

```python
def validate_financial_reconciliation(source_table, target_table, dimensions):
    """
    Comprehensive validation: counts, amounts, and hierarchy.
    
    Args:
        source_table: Source data (e.g., Planning)
        target_table: Target data (e.g., TargetSetting)
        dimensions: List of dimension columns to group by
    """
    validation_results = []
    
    # Count Validation
    count_result = validate_counts(source_table, target_table, dimensions)
    validation_results.append(count_result)
    
    # Amount Validation
    amount_result = validate_amounts(source_table, target_table, dimensions)
    validation_results.append(amount_result)
    
    # Hierarchy Validation
    hierarchy_result = validate_hierarchy(source_table, target_table)
    validation_results.append(hierarchy_result)
    
    # Overall Status
    critical_failures = [r for r in validation_results if r['Status'] == 'FAIL' and r['Severity'] == 'Critical']
    
    return {
        'OverallStatus': 'FAIL' if critical_failures else 'PASS',
        'ValidationResults': validation_results,
        'CriticalFailures': len(critical_failures)
    }

def validate_amounts(source_table, target_table, dimensions):
    """Validate that amounts reconcile within acceptable variance"""
    query = f"""
    SELECT 
        {', '.join(dimensions)},
        SUM(s.Amount) as SourceAmount,
        t.TargetAmount,
        ABS(SUM(s.Amount) - t.TargetAmount) as Variance,
        ABS(SUM(s.Amount) - t.TargetAmount) / NULLIF(t.TargetAmount, 0) * 100 as VariancePercent
    FROM {source_table} s
    LEFT JOIN {target_table} t ON {' AND '.join([f's.{d} = t.{d}' for d in dimensions])}
    GROUP BY {', '.join(dimensions)}, t.TargetAmount
    HAVING ABS(SUM(s.Amount) - t.TargetAmount) / NULLIF(t.TargetAmount, 0) * 100 > 1 -- 1% threshold
    """
    
    mismatches = execute_query(query)
    
    return {
        'ValidationType': 'Amount',
        'Status': 'FAIL' if mismatches else 'PASS',
        'Severity': 'Critical',
        'MismatchCount': len(mismatches),
        'Details': mismatches
    }
```

---

## Tasks

### Phase 1: Foundation (Basics)

#### TASK-1.1: Setup Project Structure
**Status:** todo  
**Depends on:** None  
**Estimated effort:** 2 hours

Create initial project structure and environment.

**Steps:**
- [ ] Create GitHub repository
- [ ] Setup Python virtual environment
- [ ] Install dependencies (pandas, pyodbc, pytest, python-dotenv)
- [ ] Create folder structure (src, tests, data, docs, sql)
- [ ] Install SQL Server (Express/Developer Edition) or use Azure SQL
- [ ] Install SQL Server Management Studio (SSMS)
- [ ] Configure SQL Server connection
- [ ] Test connection from Python using pyodbc
- [ ] Create README with setup instructions

#### TASK-1.2: Implement Master Data Tables
**Status:** todo  
**Depends on:** TASK-1.1  
**Estimated effort:** 4 hours

Create foundation master data tables.

**Steps:**
- [ ] Write SQL scripts for 6 core tables (Department, Product, ValueStream, Application, InternalOrder, Currency)
- [ ] Add primary keys and IsActive flags
- [ ] Create sample data insert scripts (10-20 rows each)
- [ ] Write Python module for CRUD operations
- [ ] Add unit tests for INSERT/UPDATE/DELETE/SELECT
- [ ] Test soft delete functionality

**Deliverables:**
- `sql/01_master_data_schema.sql` (execute in SSMS)
- `sql/02_master_data_sample.sql` (execute in SSMS)
- `src/master_data.py` (Python CRUD functions)
- `tests/test_master_data.py` (pytest unit tests)
- `docs/SSMS_setup_guide.md` (SSMS configuration guide)

#### TASK-1.3: Implement Plan Version Management
**Status:** todo  
**Depends on:** TASK-1.2  
**Estimated effort:** 3 hours

Create plan version tracking.

**Steps:**
- [ ] Create PlanVersion table schema
- [ ] Implement status enum (Draft/Submitted/Approved/Locked)
- [ ] Add status transition validation logic
- [ ] Create PV0 as baseline version
- [ ] Write tests for invalid transitions
- [ ] Document version strategy

**Deliverables:**
- `sql/03_plan_version_schema.sql`
- `src/plan_version.py`
- `tests/test_plan_version.py`
- `docs/version_strategy.md`

#### TASK-1.4: Implement Target Setting
**Status:** todo  
**Depends on:** TASK-1.3  
**Estimated effort:** 4 hours

Create target setting capability.

**Steps:**
- [ ] Create TargetSetting table with composite key constraint
- [ ] Implement target CRUD operations
- [ ] Add validation for positive amounts
- [ ] Create aggregation queries (sum by department)
- [ ] Write tests for composite key uniqueness
- [ ] Add sample target data

**Deliverables:**
- `sql/04_target_setting_schema.sql`
- `src/target_setting.py`
- `tests/test_target_setting.py`
- `sql/05_target_sample_data.sql`

#### TASK-1.5: Implement Planning Module
**Status:** todo  
**Depends on:** TASK-1.4  
**Estimated effort:** 5 hours

Create detailed planning records.

**Steps:**
- [ ] Create Planning table with calculated Amount column
- [ ] Implement planning CRUD with auto-calculation
- [ ] Add indexes on composite keys
- [ ] Create aggregation query to roll up to target level
- [ ] Write tests for quantity × rate calculation
- [ ] Verify multiple plans aggregate correctly

**Deliverables:**
- `sql/06_planning_schema.sql`
- `src/planning.py`
- `tests/test_planning.py`

---

### Phase 2: Intermediate (Business Rules)

#### TASK-2.1: Implement Composite Key Validation
**Status:** todo  
**Depends on:** TASK-1.5  
**Estimated effort:** 3 hours

Add duplicate composite key detection.

**Steps:**
- [ ] Create duplicate detection query
- [ ] Add pre-insert validation
- [ ] Implement clear error messages
- [ ] Create report of existing duplicates
- [ ] Write tests with intentional duplicates
- [ ] Document resolution strategies

**Deliverables:**
- `src/validators/composite_key_validator.py`
- `tests/test_composite_key_validator.py`
- `docs/duplicate_resolution.md`

#### TASK-2.2: Implement Plan Version Isolation
**Status:** todo  
**Depends on:** TASK-1.5  
**Estimated effort:** 4 hours

Enforce version isolation and PV0 protection.

**Steps:**
- [ ] Add IsBaseline flag to PlanVersion
- [ ] Implement PV0 write protection
- [ ] Add immutability for submitted plans
- [ ] Create version filter helper functions
- [ ] Write tests attempting to violate isolation
- [ ] Add audit logging for blocked attempts

**Deliverables:**
- `src/version_isolation.py`
- `tests/test_version_isolation.py`

#### TASK-2.3: Implement Count Reconciliation
**Status:** todo  
**Depends on:** TASK-2.1  
**Estimated effort:** 4 hours

Validate planning records reconcile to targets.

**Steps:**
- [ ] Create reconciliation query (IO count >= Target count)
- [ ] Build validation report
- [ ] Add warning/error thresholds
- [ ] Implement blocking logic for critical mismatches
- [ ] Write tests with missing/extra records
- [ ] Generate sample reconciliation report

**Deliverables:**
- `src/validators/count_reconciliation.py`
- `tests/test_count_reconciliation.py`
- `reports/reconciliation_template.html`

#### TASK-2.4: Implement Basic Forecasting
**Status:** todo  
**Depends on:** TASK-2.2  
**Estimated effort:** 5 hours

Create forecast generation from submitted plans.

**Steps:**
- [ ] Create Forecasting table with lineage
- [ ] Implement copy-from-plan logic
- [ ] Add growth percentage calculation
- [ ] Enforce source plan must be submitted
- [ ] Write tests for growth scenarios
- [ ] Add forecast vs plan comparison query

**Deliverables:**
- `sql/07_forecasting_schema.sql`
- `src/forecasting.py`
- `tests/test_forecasting.py`

---

### Phase 3: Advanced (Sync & Audit)

#### TASK-3.1: Implement Hierarchy Snapshot Framework
**Status:** todo  
**Depends on:** TASK-2.4  
**Estimated effort:** 6 hours

Create snapshot capability for hierarchy tracking.

**Steps:**
- [ ] Create HierarchySnapshot table
- [ ] Implement snapshot capture logic
- [ ] Add baseline snapshot on init
- [ ] Create snapshot comparison function
- [ ] Write tests for snapshot diff
- [ ] Add snapshot metadata tracking

**Deliverables:**
- `sql/08_hierarchy_snapshot_schema.sql`
- `src/snapshot/hierarchy_snapshot.py`
- `tests/test_hierarchy_snapshot.py`

#### TASK-3.2: Implement Product Movement Detection
**Status:** todo  
**Depends on:** TASK-3.1  
**Estimated effort:** 8 hours

Detect product movements between value streams.

**Steps:**
- [ ] Implement snapshot comparison algorithm
- [ ] Detect VS changes for products
- [ ] Classify movement types (simple/complex)
- [ ] Check for destination conflicts
- [ ] Write tests for all movement scenarios
- [ ] Document hard scenarios and edge cases

**Deliverables:**
- `src/sync/movement_detector.py`
- `tests/test_movement_detector.py`
- `docs/hierarchy_sync_scenarios.md`

#### TASK-3.3: Implement Hierarchy Sync Engine
**Status:** todo  
**Depends on:** TASK-3.2  
**Estimated effort:** 10 hours

Execute target synchronization based on movements.

**Steps:**
- [ ] Implement sync strategy (Move/Merge/Exception)
- [ ] Add duplicate composite key check before sync
- [ ] Execute MERGE operations on targets
- [ ] Validate financial totals preserved
- [ ] Add rollback on sync failure
- [ ] Write comprehensive sync tests

**Deliverables:**
- `src/sync/sync_engine.py`
- `tests/test_sync_engine.py`

#### TASK-3.4: Implement Audit Framework
**Status:** todo  
**Depends on:** TASK-1.5  
**Estimated effort:** 6 hours

Track all changes with OLD_ROW/NEW_ROW pattern.

**Steps:**
- [ ] Create AuditLog table
- [ ] Implement automatic change capture
- [ ] Store OLD and NEW row as JSON
- [ ] Add audit triggers or application-level hooks
- [ ] Create audit history query functions
- [ ] Write tests for INSERT/UPDATE/DELETE tracking

**Deliverables:**
- `sql/09_audit_log_schema.sql`
- `src/audit/audit_logger.py`
- `tests/test_audit_logger.py`

#### TASK-3.5: Implement Snapshot Framework (General)
**Status:** todo  
**Depends on:** TASK-3.4  
**Estimated effort:** 5 hours

Store point-in-time snapshots of all tables.

**Steps:**
- [ ] Create Snapshot metadata table
- [ ] Implement snapshot capture for targets/plans/forecasts
- [ ] Add daily snapshot scheduler
- [ ] Create snapshot comparison reports
- [ ] Add restore from snapshot capability
- [ ] Write tests for snapshot operations

**Deliverables:**
- `sql/10_snapshot_schema.sql`
- `src/snapshot/snapshot_manager.py`
- `tests/test_snapshot_manager.py`

---

### Phase 4: Staff-Level (Complex Scenarios)

#### TASK-4.1: Implement Duplicate Resolution Framework
**Status:** todo  
**Depends on:** TASK-3.3  
**Estimated effort:** 8 hours

Handle duplicate composite key resolution.

**Steps:**
- [ ] Create duplicate detection report
- [ ] Implement merge strategy (sum amounts)
- [ ] Implement keep-latest strategy
- [ ] Add manual review workflow
- [ ] Block sync when duplicates exist
- [ ] Write tests for all resolution strategies
- [ ] Document business tradeoffs

**Deliverables:**
- `src/resolution/duplicate_resolver.py`
- `tests/test_duplicate_resolver.py`
- `docs/duplicate_resolution_strategies.md`

#### TASK-4.2: Implement Triple-Key Movement Handler
**Status:** todo  
**Depends on:** TASK-3.3  
**Estimated effort:** 10 hours

Handle Portfolio + VS + Product simultaneous changes.

**Steps:**
- [ ] Create TripleKeyMapping table
- [ ] Detect triple-key changes in snapshots
- [ ] Implement deterministic mapping logic
- [ ] Add confidence scoring
- [ ] Flag low-confidence mappings for review
- [ ] Validate financial reconciliation
- [ ] Write tests for 1-to-1, 1-to-many, many-to-1 scenarios

**Deliverables:**
- `sql/11_triple_key_mapping_schema.sql`
- `src/sync/triple_key_handler.py`
- `tests/test_triple_key_handler.py`
- `docs/triple_key_scenarios.md`

#### TASK-4.3: Implement Forecast Takeover Engine
**Status:** todo  
**Depends on:** TASK-2.4  
**Estimated effort:** 8 hours

Handle source plan changes after forecast created.

**Steps:**
- [ ] Detect source plan modifications
- [ ] Compare original vs revised amounts
- [ ] Implement takeover strategy (recalc/preserve/hybrid)
- [ ] Add manual override flag
- [ ] Create variance report (forecast vs latest plan)
- [ ] Write tests for all takeover scenarios
- [ ] Document business decision rationale

**Deliverables:**
- `src/forecast/takeover_engine.py`
- `tests/test_takeover_engine.py`
- `docs/forecast_takeover_strategy.md`

#### TASK-4.4: Implement Validation Engine Framework
**Status:** todo  
**Depends on:** TASK-2.3  
**Estimated effort:** 10 hours

Create comprehensive validation framework.

**Steps:**
- [ ] Create ValidationRule and ValidationResult tables
- [ ] Implement count validation
- [ ] Implement amount validation with thresholds
- [ ] Implement hierarchy referential integrity checks
- [ ] Create validation rule engine (configurable)
- [ ] Generate validation reports
- [ ] Write tests for all validation types
- [ ] Add critical failure blocking logic

**Deliverables:**
- `sql/12_validation_framework_schema.sql`
- `src/validators/validation_engine.py`
- `tests/test_validation_engine.py`
- `reports/validation_report_template.html`

---

### Phase 5: Principal-Level (Architecture & Scale)

#### TASK-5.1: Design & Document Granularity Migration
**Status:** todo  
**Depends on:** TASK-4.4  
**Estimated effort:** 12 hours

Create architecture for granularity change (VS+Product → VS+Product+App).

**Steps:**
- [ ] Write Architecture Decision Record (ADR)
- [ ] Document three solution options with tradeoffs
- [ ] Choose strategy and justify decision
- [ ] Design migration scripts
- [ ] Create rollback plan
- [ ] Write validation queries
- [ ] Perform impact analysis
- [ ] Create backward compatibility view
- [ ] Document zero-downtime approach

**Deliverables:**
- `docs/adr/001_granularity_migration.md`
- `migration/granularity_change_migration.sql`
- `migration/granularity_change_rollback.sql`
- `migration/validation_queries.sql`

#### TASK-5.2: Implement Performance Optimization
**Status:** todo  
**Depends on:** TASK-1.5  
**Estimated effort:** 16 hours

Optimize for 10M+ records with <15 min processing.

**Steps:**
- [ ] Benchmark baseline performance
- [ ] Implement table partitioning by FiscalYear and PlanVersionID
- [ ] Add indexes on hot query paths
- [ ] Create summary aggregation tables
- [ ] Implement caching strategy for master data
- [ ] Use broadcast joins in Spark
- [ ] Optimize SQL query plans
- [ ] Test with 10M record dataset
- [ ] Achieve <15 min notebook execution
- [ ] Document all optimizations with before/after metrics

**Deliverables:**
- `docs/performance_optimization.md`
- `sql/13_partitioning_strategy.sql`
- `sql/14_indexing_strategy.sql`
- `sql/15_aggregation_tables.sql`
- `tests/performance_tests.py`
- `notebooks/performance_benchmark.ipynb`

#### TASK-5.3: Design Zero-Downtime Sync Architecture
**Status:** todo  
**Depends on:** TASK-3.3  
**Estimated effort:** 12 hours

Design hierarchy sync without system downtime.

**Steps:**
- [ ] Write ADR comparing three approaches (Read Replica/Shadow Table/Versioned)
- [ ] Choose architecture with justification
- [ ] Design implementation plan
- [ ] Create rollback strategy
- [ ] Design concurrent user handling
- [ ] Document lock windows
- [ ] Create monitoring and alerting plan
- [ ] Write load testing scenarios

**Deliverables:**
- `docs/adr/002_zero_downtime_sync.md`
- `docs/zero_downtime_implementation_plan.md`
- `tests/concurrent_user_tests.py`

#### TASK-5.4: Implement Transaction Management
**Status:** todo  
**Depends on:** TASK-1.5  
**Estimated effort:** 10 hours

Add robust transaction handling and concurrency control.

**Steps:**
- [ ] Create transaction wrapper utility
- [ ] Implement configurable isolation levels
- [ ] Add optimistic locking (RowVersion column)
- [ ] Implement deadlock detection and retry
- [ ] Add transaction timeout configuration
- [ ] Create rollback logging
- [ ] Write tests for partial failure scenarios
- [ ] Test concurrent update scenarios
- [ ] Document transaction strategy per operation type

**Deliverables:**
- `src/database/transaction_manager.py`
- `tests/test_transaction_manager.py`
- `tests/test_concurrency.py`
- `docs/transaction_strategy.md`

#### TASK-5.5: Implement Data Quality Framework
**Status:** todo  
**Depends on:** TASK-1.2  
**Estimated effort:** 12 hours

Handle fuzzy matching and data cleansing.

**Steps:**
- [ ] Create DataQualityRules table
- [ ] Implement string normalization (trim, lowercase, space removal)
- [ ] Add fuzzy matching using Levenshtein distance
- [ ] Implement NULL standardization
- [ ] Create potential duplicate flagging (85-99% match)
- [ ] Add human review workflow
- [ ] Create cleansing audit trail
- [ ] Optimize for 1M+ records
- [ ] Write tests for all match scenarios
- [ ] Generate data quality reports

**Deliverables:**
- `sql/16_data_quality_schema.sql`
- `src/quality/data_quality_engine.py`
- `src/quality/fuzzy_matcher.py`
- `tests/test_data_quality.py`
- `reports/data_quality_report_template.html`

#### TASK-5.6: Implement Power BI Semantic Layer
**Status:** todo  
**Depends on:** TASK-5.2  
**Estimated effort:** 8 hours

Create star schema for efficient reporting.

**Steps:**
- [ ] Design dimension tables (DimDepartment, DimProduct, etc.)
- [ ] Create fact tables (FactTarget, FactPlanning, FactForecast)
- [ ] Implement slowly changing dimensions (SCD Type 2)
- [ ] Create Power BI measures (Budget vs Forecast, Variance)
- [ ] Optimize for <5 sec dashboard refresh
- [ ] Write DAX for common calculations
- [ ] Create sample dashboard
- [ ] Document semantic model design

**Deliverables:**
- `sql/17_star_schema.sql`
- `powerbi/EFPF_SemanticModel.pbix`
- `powerbi/measures.dax`
- `docs/semantic_layer_design.md`

---

## Learning Milestones

### Milestone 1: Foundation Complete
**Criteria:** Tasks 1.1-1.5 complete
**Skills Learned:**
- SQL schema design
- Primary and foreign keys
- Basic CRUD operations
- Calculated columns
- Simple aggregations

### Milestone 2: Business Rules Mastery
**Criteria:** Tasks 2.1-2.4 complete
**Skills Learned:**
- Composite key constraints
- Data isolation patterns
- Validation logic
- Business rule enforcement
- Immutability patterns

### Milestone 3: Advanced Patterns
**Criteria:** Tasks 3.1-3.5 complete
**Skills Learned:**
- Snapshot comparison
- Delta processing
- MERGE operations
- Audit trails (SCD Type 2)
- Temporal data patterns

### Milestone 4: Staff-Level Thinking
**Criteria:** Tasks 4.1-4.4 complete
**Skills Learned:**
- Conflict resolution strategies
- Multi-dimensional changes
- Override logic
- Comprehensive validation
- Edge case handling

### Milestone 5: Principal-Level Architecture
**Criteria:** Tasks 5.1-5.6 complete
**Skills Learned:**
- Architecture Decision Records
- Schema evolution
- Performance optimization
- Concurrency control
- Zero-downtime deployments
- Data quality frameworks
- Semantic modeling

---

## Hidden Challenges (Intentional Complexity)

These edge cases will be injected during implementation to teach production debugging:

### Challenge 1: Schema Drift
**Injection Point:** TASK-3.3  
**Scenario:** Hierarchy snapshot columns change (add Portfolio), existing sync logic breaks  
**Learning:** Schema evolution handling, backward compatibility

### Challenge 2: NULL Explosion
**Injection Point:** TASK-2.3  
**Scenario:** Planning records have NULL ApplicationID, aggregation returns incorrect counts  
**Learning:** NULL handling, COALESCE, referential integrity

### Challenge 3: Currency Mismatch
**Injection Point:** TASK-2.4  
**Scenario:** Forecast created in USD, source plan revised in EUR  
**Learning:** Currency conversion, data quality checks

### Challenge 4: Deadlock
**Injection Point:** TASK-5.4  
**Scenario:** Two users update same target simultaneously  
**Learning:** Locking strategies, isolation levels, retry logic

### Challenge 5: Partial Commit
**Injection Point:** TASK-3.3  
**Scenario:** Sync updates 5000 rows, fails at row 4999  
**Learning:** Transaction management, rollback vs retry

### Challenge 6: Missing Dimension
**Injection Point:** TASK-4.4  
**Scenario:** Planning record references ProductID that doesn't exist in Product table  
**Learning:** Referential integrity, orphan detection

### Challenge 7: Duplicate Key Race
**Injection Point:** TASK-4.1  
**Scenario:** Two processes create same VS+Product combination simultaneously  
**Learning:** Race conditions, unique constraints, error handling

### Challenge 8: Snapshot Inconsistency
**Injection Point:** TASK-3.5  
**Scenario:** Snapshot totals don't match source table totals  
**Learning:** Transaction isolation, snapshot timing, consistency checks

### Challenge 9: Performance Cliff
**Injection Point:** TASK-5.2  
**Scenario:** Query works with 1M rows, times out at 10M rows  
**Learning:** Query plan analysis, index tuning, partitioning

### Challenge 10: Forecast Orphan
**Injection Point:** TASK-4.3  
**Scenario:** Source PlanVersion deleted, forecast still references it  
**Learning:** Foreign key constraints, cascade deletes, lineage preservation

---

## Success Criteria

### Technical Criteria
- [ ] All 30+ tasks completed
- [ ] 90%+ test coverage
- [ ] Performance targets met (<15 min processing, <5 sec dashboard)
- [ ] All 10 hidden challenges discovered and resolved
- [ ] Zero critical bugs in production simulation

### Learning Criteria
- [ ] Can explain composite key strategy and tradeoffs
- [ ] Can design and implement MERGE operations
- [ ] Can handle concurrent update scenarios
- [ ] Can write ADRs for architecture decisions
- [ ] Can optimize queries for 10M+ records
- [ ] Can design zero-downtime migrations
- [ ] Can implement audit trails and SCD Type 2
- [ ] Can build semantic models for BI

### Documentation Criteria
- [ ] All algorithms documented
- [ ] 2+ ADRs written
- [ ] Edge cases documented with resolution strategies
- [ ] Performance optimization guide created
- [ ] Troubleshooting guide created

---

## Non-Functional Requirements

### Scalability
- Support 10M+ planning records
- Support 1000+ concurrent targets
- Support 100+ plan versions

### Reliability
- 99.9% uptime target
- Automatic retry for transient failures
- Comprehensive error logging

### Auditability
- Every change logged
- Point-in-time recovery available
- Complete audit trail for compliance

### Security
- Role-based access control (future enhancement)
- Sensitive data encryption (future enhancement)
- Audit log immutability

### Performance
- Notebook execution: <15 minutes
- Dashboard refresh: <5 seconds
- Query response: <3 seconds (90th percentile)
- Concurrent user support: 50+

---

## Future Enhancements

### Phase 6: Real-Time (Future)
- Change Data Capture (CDC)
- Streaming sync with Fabric Eventstream
- Real-time validation
- Live dashboard updates

### Phase 7: Intelligence (Future)
- AI-powered budget recommendations
- Anomaly detection
- Forecast accuracy prediction
- LLM planning assistant

### Phase 8: Advanced Features (Future)
- Multi-currency automatic conversion
- What-if scenario modeling
- Collaboration and commenting
- Workflow automation
- Mobile app

---

## Getting Started

To begin implementation:

1. **Start with TASK-1.1** (Setup Project Structure)
2. **Progress sequentially** through Phase 1 (Foundation)
3. **Complete all tests** before moving to next phase
4. **Document learnings** after each milestone
5. **Expect and embrace failures** - they teach production debugging

Remember: This is not about finishing quickly. It's about learning deeply.

---

**Spec Version:** 1.0.0  
**Created:** 2026-06-18  
**Status:** Ready for Implementation
