# EFPF Platform - Data Catalog & Source Systems

## Bronze Layer Data Sources (15 Enterprise Sources)

---

## Overview

The EFPF platform ingests data from 15 different source systems representing typical enterprise data sources. Data lands in Bronze layer (raw format) before transformation to Silver (cleansed) and Gold (business-ready) layers.

### Data Volume Categories

**🔴 Large Data Sources (Millions of Rows)**
- 2-3 sources with 5M-50M records
- 100-200 columns
- High velocity, high volume

**🟡 Medium Data Sources (Thousands of Rows)**
- 4-5 sources with 10K-500K records  
- 50-70 columns
- Moderate velocity

**🟢 Small Data Sources (Reference Data)**
- 8-10 sources with 100-10K records
- 10-25 columns
- Low velocity, high value

---

## Data Source Catalog

### 🔴 LARGE DATA SOURCES (Millions of Records)

#### 1. Employee Transactions (ERP System)
**Source:** SAP ERP  
**Format:** CSV  
**Frequency:** Daily (Incremental)  
**Volume:** 25M rows  
**Columns:** 180 columns

**Schema:**
```
TransactionID,EmployeeID,DepartmentID,CostCenterID,InternalOrderID,
TransactionDate,TransactionType,Amount,Currency,FiscalYear,FiscalPeriod,
PostingDate,DocumentNumber,Reference,VendorID,CustomerID,ProjectID,
WBSElement,ActivityType,QuantityPosted,UnitOfMeasure,TaxCode,
TaxAmount,BaseAmount,ExchangeRate,LocalCurrency,CompanyCode,
BusinessArea,ProfitCenter,Segment,PartnerProfitCenter,TradingPartner,
MaterialNumber,Plant,StorageLocation,Batch,SerialNumber,
PurchaseOrder,POItem,SalesOrder,SOItem,DeliveryNumber,
InvoiceNumber,PaymentTerms,PaymentMethod,BankAccount,ClearingDate,
ClearingDocument,ReversalIndicator,ReversalDate,ReversalReason,
UserID,EntryDate,EntryTime,ChangedBy,ChangedDate,
WorkflowStatus,ApprovalStatus,ApproverID,ApprovalDate,Comments,
LineItemText,HeaderText,AssignmentField,AllocationField,OriginatingSystem,
InterfaceID,BatchID,LoadDate,LoadTime,RecordSource,
... (180 total columns including custom fields, GL accounts, etc.)
```

**Sample File:** `data/bronze/employee_transactions/emp_trans_20260618.csv`

**Characteristics:**
- Financial transactions from all employees
- Mix of expenses, time tracking, travel, purchases
- Updated daily with previous day's transactions
- Partitioned by FiscalYear and Month
- Critical for planning and actuals comparison

---

#### 2. Budget Actuals History (Financial System)
**Source:** Oracle Financials  
**Format:** Parquet  
**Frequency:** Monthly (Full Load)  
**Volume:** 50M rows  
**Columns:** 150 columns

**Schema:**
```
ActualID,FiscalYear,FiscalPeriod,CalendarMonth,CalendarQuarter,
DepartmentID,DepartmentName,DepartmentLevel1,DepartmentLevel2,DepartmentLevel3,
ValueStreamID,ValueStreamName,PortfolioID,PortfolioName,
ProductID,ProductName,ProductCategory,ProductFamily,ProductLine,
ApplicationID,ApplicationName,ApplicationOwner,ApplicationType,
InternalOrderID,IODescription,IOCategory,IOType,IOStatus,
CostCenterID,CostCenterName,CostCenterOwner,CostCenterType,
GLAccount,GLAccountName,GLAccountType,GLAccountCategory,
Amount,Currency,ExchangeRate,AmountUSD,AmountLocal,
BudgetAmount,VarianceAmount,VariancePercent,
Quantity,UnitOfMeasure,Rate,
TransactionDate,PostingDate,ValueDate,DocumentDate,
DocumentNumber,DocumentType,ReferenceNumber,
VendorID,VendorName,VendorCategory,
CustomerID,CustomerName,CustomerSegment,
ProjectID,ProjectName,ProjectPhase,ProjectManager,
EmployeeID,EmployeeName,EmployeeRole,EmployeeLevel,
LocationID,LocationName,Country,Region,City,
AssetID,AssetDescription,AssetCategory,AssetValue,
TaxCode,TaxAmount,TaxJurisdiction,
PaymentTerms,PaymentStatus,PaymentDate,PaymentMethod,
AllocationKey,AllocationPercent,AllocationMethod,
SourceSystem,InterfaceID,BatchID,ExtractDate,
... (150 total columns)
```

**Sample File:** `data/bronze/actuals_history/actuals_202605.parquet`

**Characteristics:**
- 5+ years of historical financial actuals
- Includes all GL postings and allocations
- Used for trend analysis and forecast accuracy
- Partitioned by FiscalYear and FiscalPeriod
- Joins with targets for variance analysis

---

#### 3. Planning Submission History (Planning System)
**Source:** Anaplan / Custom Planning App  
**Format:** JSON (nested)  
**Frequency:** Real-time (Streaming)  
**Volume:** 15M rows  
**Columns:** 120+ fields (nested JSON)

**Schema:**
```json
{
  "submissionId": "string",
  "planVersionId": "string",
  "planVersionName": "string",
  "submissionDate": "datetime",
  "submittedBy": "string",
  "submitterEmail": "string",
  "submitterDepartment": "string",
  "approvalStatus": "string",
  "approvalChain": [
    {
      "approverLevel": "int",
      "approverName": "string",
      "approverEmail": "string",
      "approvalDate": "datetime",
      "approvalAction": "string",
      "comments": "string"
    }
  ],
  "planDetails": {
    "fiscalYear": "int",
    "departmentId": "string",
    "valueStreamId": "string",
    "productId": "string",
    "applicationId": "string",
    "internalOrderId": "string",
    "targetAmount": "decimal",
    "plannedAmount": "decimal",
    "variance": "decimal",
    "variancePercent": "decimal",
    "currency": "string"
  },
  "lineItems": [
    {
      "lineItemId": "string",
      "category": "string",
      "subcategory": "string",
      "description": "string",
      "quantity": "decimal",
      "rate": "decimal",
      "amount": "decimal",
      "startDate": "date",
      "endDate": "date",
      "recurrence": "string",
      "justification": "string",
      "assumptions": "string"
    }
  ],
  "metadata": {
    "source": "string",
    "batchId": "string",
    "ingestTime": "datetime",
    "recordVersion": "int"
  }
}
```

**Sample File:** `data/bronze/planning_submissions/submissions_20260601_20260630.json`

**Characteristics:**
- All planning submissions and approvals
- Nested JSON structure (need flattening)
- Real-time streaming via Kafka/EventHub
- Stores complete approval workflow
- Critical for audit trail

---

### 🟡 MEDIUM DATA SOURCES (Thousands of Records)

#### 4. Employee Master Data (HR System)
**Source:** Workday  
**Format:** CSV  
**Frequency:** Daily (Full Load)  
**Volume:** 50,000 rows  
**Columns:** 65 columns

**Schema:**
```
EmployeeID,FirstName,LastName,FullName,EmailAddress,WorkEmail,
PhoneNumber,MobileNumber,DateOfBirth,HireDate,TerminationDate,
EmploymentStatus,EmploymentType,JobTitle,JobFamily,JobLevel,
DepartmentID,DepartmentName,CostCenterID,BusinessUnit,
ManagerID,ManagerName,ManagerEmail,
LocationID,LocationName,City,State,Country,Region,
CompensationGrade,AnnualSalary,Currency,PayFrequency,
SkillSet,Certifications,Education,Degree,University,
PerformanceRating,LastReviewDate,NextReviewDate,
VisaStatus,WorkPermitExpiry,BackgroundCheckStatus,
BadgeNumber,SystemAccess,LDAPUsername,ActiveDirectoryGroup,
EmergencyContactName,EmergencyContactPhone,EmergencyContactRelation,
BankName,BankAccountNumber,TaxID,
IsActive,CreatedDate,CreatedBy,ModifiedDate,ModifiedBy,
SourceSystem,SyncDate,RecordHash
... (65 total columns)
```

**Sample File:** `data/bronze/hr_employee/employees_20260618.csv`

---

#### 5. Vendor Master Data (Procurement System)
**Source:** Ariba / SAP MM  
**Format:** XML  
**Frequency:** Weekly  
**Volume:** 120,000 rows  
**Columns:** 55 columns

**Schema (XML):**
```xml
<Vendor>
  <VendorID>string</VendorID>
  <VendorName>string</VendorName>
  <VendorCategory>string</VendorCategory>
  <VendorType>string</VendorType>
  <TaxID>string</TaxID>
  <DUNS>string</DUNS>
  <Address>
    <Street>string</Street>
    <City>string</City>
    <State>string</State>
    <PostalCode>string</PostalCode>
    <Country>string</Country>
  </Address>
  <ContactInfo>
    <PrimaryContact>string</PrimaryContact>
    <Email>string</Email>
    <Phone>string</Phone>
  </ContactInfo>
  <FinancialInfo>
    <PaymentTerms>string</PaymentTerms>
    <Currency>string</Currency>
    <BankName>string</BankName>
    <BankAccount>string</BankAccount>
    <CreditLimit>decimal</CreditLimit>
  </FinancialInfo>
  <Ratings>
    <PerformanceScore>decimal</PerformanceScore>
    <QualityRating>string</QualityRating>
    <DeliveryRating>string</DeliveryRating>
  </Ratings>
  <Compliance>
    <InsuranceExpiry>date</InsuranceExpiry>
    <W9Status>string</W9Status>
    <DiversityStatus>string</DiversityStatus>
  </Compliance>
  <Metadata>
    <IsActive>bool</IsActive>
    <CreatedDate>datetime</CreatedDate>
    <ModifiedDate>datetime</ModifiedDate>
  </Metadata>
</Vendor>
```

**Sample File:** `data/bronze/vendor_master/vendors_20260615.xml`

---

#### 6. Project Portfolio Data (PPM System)
**Source:** Microsoft Project Server / Jira  
**Format:** JSON  
**Frequency:** Daily  
**Volume:** 25,000 rows  
**Columns:** 70 fields

**Schema:**
```json
{
  "projectId": "string",
  "projectCode": "string",
  "projectName": "string",
  "projectType": "string",
  "projectCategory": "string",
  "portfolioId": "string",
  "portfolioName": "string",
  "valueStreamId": "string",
  "departmentId": "string",
  "businessOwner": "string",
  "projectManager": "string",
  "projectSponsor": "string",
  "startDate": "date",
  "endDate": "date",
  "plannedDuration": "int",
  "actualDuration": "int",
  "status": "string",
  "phase": "string",
  "healthStatus": "string",
  "budgetPlanned": "decimal",
  "budgetActual": "decimal",
  "budgetRemaining": "decimal",
  "currency": "string",
  "FTEPlanned": "decimal",
  "FTEActual": "decimal",
  "milestones": [
    {
      "milestoneName": "string",
      "plannedDate": "date",
      "actualDate": "date",
      "status": "string"
    }
  ],
  "risks": [
    {
      "riskId": "string",
      "description": "string",
      "severity": "string",
      "mitigation": "string"
    }
  ],
  "dependencies": ["projectId1", "projectId2"],
  "tags": ["tag1", "tag2"]
}
```

**Sample File:** `data/bronze/project_portfolio/projects_20260618.json`

---

#### 7. Application Inventory (CMDB)
**Source:** ServiceNow / CMDB  
**Format:** CSV  
**Frequency:** Weekly  
**Volume:** 8,500 rows  
**Columns:** 58 columns

**Schema:**
```
ApplicationID,ApplicationName,ApplicationCode,ApplicationAlias,
ApplicationType,ApplicationCategory,Criticality,BusinessFunction,
Owner,TechnicalOwner,BusinessOwner,ProductOwner,
DepartmentID,ValueStreamID,PortfolioID,
Vendor,LicenseType,LicenseCount,LicenseCost,AnnualMaintenanceCost,
HostingType,CloudProvider,DataCenter,Environment,
URL,DatabaseType,DatabaseSize,StorageSize,
UserCount,ActiveUserCount,TransactionVolume,
TechnologyStack,ProgrammingLanguages,Frameworks,
IntegrationPoints,APIEndpoints,
ComplianceRequirements,DataClassification,SecurityLevel,
IncidentCount,DowntimeHours,Availability,
GoLiveDate,LastUpgradeDate,NextUpgradeDate,EndOfLifeDate,
SupportTier,SupportVendor,SupportCost,
BackupFrequency,DisasterRecoveryRTO,DisasterRecoveryRPO,
IsActive,CreatedDate,ModifiedDate,LastAuditDate
... (58 total columns)
```

**Sample File:** `data/bronze/application_inventory/applications_20260615.csv`

---

#### 8. Asset Register (Fixed Assets)
**Source:** Asset Management System  
**Format:** Parquet  
**Frequency:** Monthly  
**Volume:** 450,000 rows  
**Columns:** 62 columns

**Sample File:** `data/bronze/asset_register/assets_202606.parquet`

**Columns:** AssetID, AssetTag, AssetDescription, AssetCategory, AssetType, PurchaseDate, PurchasePrice, Currency, CurrentValue, DepreciationMethod, DepreciationRate, AccumulatedDepreciation, NetBookValue, UsefulLife, RemainingLife, LocationID, DepartmentID, CustodianEmployeeID, VendorID, Manufacturer, Model, SerialNumber, Warranty, ExpiryDate, MaintenanceContract, LastMaintenanceDate, NextMaintenanceDate, AssetStatus, DisposalDate, DisposalValue, etc.

---

### 🟢 SMALL DATA SOURCES (Reference/Master Data)

#### 9. Department Hierarchy (HR System)
**Source:** Workday  
**Format:** CSV  
**Frequency:** Weekly  
**Volume:** 850 rows  
**Columns:** 18 columns

**Schema:**
```
DepartmentID,DepartmentCode,DepartmentName,DepartmentLevel,
ParentDepartmentID,ParentDepartmentName,
DepartmentHead,DepartmentHeadEmail,
CostCenterID,ProfitCenterID,
BusinessUnitID,DivisionID,
Country,Region,Location,
IsActive,EffectiveDate,EndDate
```

**Sample File:** `data/bronze/department_hierarchy/departments_20260615.csv`

---

#### 10. Product Catalog (Product Management)
**Source:** Product Master System  
**Format:** JSON  
**Frequency:** Daily  
**Volume:** 3,200 rows  
**Columns:** 22 fields

**Schema:**
```json
{
  "productId": "string",
  "productCode": "string",
  "productName": "string",
  "productFamily": "string",
  "productLine": "string",
  "productCategory": "string",
  "valueStreamId": "string",
  "portfolioId": "string",
  "productManager": "string",
  "businessOwner": "string",
  "launchDate": "date",
  "endOfLifeDate": "date",
  "status": "string",
  "targetMarket": "string",
  "revenueModel": "string",
  "isActive": "bool",
  "createdDate": "datetime",
  "modifiedDate": "datetime",
  "tags": ["tag1", "tag2"]
}
```

**Sample File:** `data/bronze/product_catalog/products_20260618.json`

---

#### 11. Value Stream Mapping (Strategy System)
**Source:** Strategic Planning System  
**Format:** CSV  
**Frequency:** Monthly  
**Volume:** 180 rows  
**Columns:** 15 columns

**Schema:**
```
ValueStreamID,ValueStreamName,ValueStreamCode,
PortfolioID,PortfolioName,
BusinessUnit,Division,
ValueStreamLead,ValueStreamLeadEmail,
AnnualBudget,Currency,FTECount,
IsActive,EffectiveDate,EndDate
```

**Sample File:** `data/bronze/value_streams/value_streams_202606.csv`

---

#### 12. Cost Center Master (Finance System)
**Source:** SAP FI/CO  
**Format:** CSV  
**Frequency:** Weekly  
**Volume:** 2,400 rows  
**Columns:** 20 columns

**Schema:**
```
CostCenterID,CostCenterCode,CostCenterName,CostCenterType,
DepartmentID,BusinessArea,CompanyCode,ControllingArea,
ResponsiblePerson,ResponsiblePersonEmail,
Currency,StandardHierarchy,AlternativeHierarchy,
ValidFrom,ValidTo,IsActive,
CreatedDate,CreatedBy,ModifiedDate,ModifiedBy
```

**Sample File:** `data/bronze/cost_centers/cost_centers_20260615.csv`

---

#### 13. Internal Order Master (Finance System)
**Source:** SAP CO  
**Format:** CSV  
**Frequency:** Daily  
**Volume:** 9,800 rows  
**Columns:** 25 columns

**Schema:**
```
InternalOrderID,OrderNumber,OrderDescription,OrderType,
OrderCategory,DepartmentID,CostCenterID,ProfitCenterID,
ResponsiblePerson,Applicant,
PlannedCost,ActualCost,CommittedCost,Available,Currency,
StartDate,EndDate,SettlementRule,SettlementReceiver,
Status,IsActive,
CreatedDate,CreatedBy,ModifiedDate,ModifiedBy
```

**Sample File:** `data/bronze/internal_orders/internal_orders_20260618.csv`

---

#### 14. Currency Exchange Rates (Treasury System)
**Source:** Bloomberg / Treasury System  
**Format:** JSON  
**Frequency:** Daily  
**Volume:** 50,000 rows (historical rates)  
**Columns:** 12 fields

**Schema:**
```json
{
  "rateId": "string",
  "effectiveDate": "date",
  "fromCurrency": "string",
  "toCurrency": "string",
  "exchangeRate": "decimal",
  "rateType": "string",
  "source": "string",
  "bidRate": "decimal",
  "askRate": "decimal",
  "midRate": "decimal",
  "createdDate": "datetime",
  "isActive": "bool"
}
```

**Sample File:** `data/bronze/exchange_rates/rates_20260618.json`

---

#### 15. Geography Master (Reference Data)
**Source:** MDM System  
**Format:** CSV  
**Frequency:** Quarterly  
**Volume:** 5,600 rows  
**Columns:** 14 columns

**Schema:**
```
GeographyID,LocationCode,LocationName,LocationType,
Country,CountryCode,Region,SubRegion,
City,StateProvince,PostalCode,Latitude,Longitude,
IsActive
```

**Sample File:** `data/bronze/geography/geography_Q2_2026.csv`

---

## Data Source Summary Table

| # | Source Name | Format | Volume | Columns | Frequency | System |
|---|-------------|--------|--------|---------|-----------|--------|
| 1 | Employee Transactions | CSV | 25M | 180 | Daily | SAP ERP |
| 2 | Budget Actuals History | Parquet | 50M | 150 | Monthly | Oracle Fin |
| 3 | Planning Submissions | JSON | 15M | 120+ | Real-time | Anaplan |
| 4 | Employee Master | CSV | 50K | 65 | Daily | Workday |
| 5 | Vendor Master | XML | 120K | 55 | Weekly | Ariba |
| 6 | Project Portfolio | JSON | 25K | 70 | Daily | MS Project |
| 7 | Application Inventory | CSV | 8.5K | 58 | Weekly | ServiceNow |
| 8 | Asset Register | Parquet | 450K | 62 | Monthly | Asset Mgmt |
| 9 | Department Hierarchy | CSV | 850 | 18 | Weekly | Workday |
| 10 | Product Catalog | JSON | 3.2K | 22 | Daily | Product Mgmt |
| 11 | Value Stream Mapping | CSV | 180 | 15 | Monthly | Strategy |
| 12 | Cost Center Master | CSV | 2.4K | 20 | Weekly | SAP FI/CO |
| 13 | Internal Order Master | CSV | 9.8K | 25 | Daily | SAP CO |
| 14 | Currency Exchange Rates | JSON | 50K | 12 | Daily | Bloomberg |
| 15 | Geography Master | CSV | 5.6K | 14 | Quarterly | MDM |

**Total Records:** ~90M+ rows across all sources  
**Format Mix:** 7 CSV, 5 JSON, 2 Parquet, 1 XML

---

## Data Lake Structure (Bronze Layer)

```
data/
└── bronze/
    ├── employee_transactions/     # 25M rows, 180 cols
    │   ├── emp_trans_20260601.csv
    │   ├── emp_trans_20260602.csv
    │   └── ... (daily files)
    ├── actuals_history/           # 50M rows, 150 cols
    │   ├── actuals_202601.parquet
    │   ├── actuals_202602.parquet
    │   └── ... (monthly files)
    ├── planning_submissions/       # 15M rows, 120+ fields
    │   ├── submissions_20260601_20260630.json
    │   └── ... (monthly files)
    ├── hr_employee/               # 50K rows, 65 cols
    ├── vendor_master/             # 120K rows, 55 cols
    ├── project_portfolio/         # 25K rows, 70 fields
    ├── application_inventory/     # 8.5K rows, 58 cols
    ├── asset_register/            # 450K rows, 62 cols
    ├── department_hierarchy/      # 850 rows, 18 cols
    ├── product_catalog/           # 3.2K rows, 22 fields
    ├── value_streams/             # 180 rows, 15 cols
    ├── cost_centers/              # 2.4K rows, 20 cols
    ├── internal_orders/           # 9.8K rows, 25 cols
    ├── exchange_rates/            # 50K rows, 12 fields
    └── geography/                 # 5.6K rows, 14 cols
```

---

## Next Steps

1. **Data Generation Scripts** - Create Python scripts to generate realistic sample data
2. **Data Ingestion Pipelines** - Build Bronze layer ingestion (Python + PySpark)
3. **Data Profiling** - Analyze data quality, completeness, distributions
4. **Silver Layer** - Cleanse, standardize, deduplicate
5. **Gold Layer** - Business-ready dimensional models

---

**Document Version:** 1.0  
**Last Updated:** June 18, 2026
