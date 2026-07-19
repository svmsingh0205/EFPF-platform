# EFPF Platform - Complete Project Requirements

## Software & Tools Required

### 1. Database Layer

**SQL Server (Choose One):**
- ✅ SQL Server 2019 Express (Free, Recommended for Learning)
  - Download: https://www.microsoft.com/en-us/sql-server/sql-server-downloads
  - Limit: 10 GB database
  - Best for: Resume project, local development

- ✅ SQL Server 2019 Developer Edition (Free)
  - Download: Same link as above
  - Full Enterprise features
  - Best for: Advanced learning, testing at scale

- ✅ Azure SQL Database (Paid)
  - Portal: https://portal.azure.com
  - Best for: Cloud deployment, production

**SQL Server Management Studio (SSMS):**
- Version: SSMS 19 or later
- Download: https://docs.microsoft.com/en-us/sql/ssms/download-sql-server-management-studio-ssms
- Purpose: Database design, query development, administration

---

### 2. Python Development

**Python:**
- Version: Python 3.9 or higher
- Download: https://www.python.org/downloads/
- Ensure "Add Python to PATH" is checked during installation

**Python Libraries:**
```bash
pip install pyodbc          # SQL Server connectivity
pip install pandas          # Data manipulation
pip install numpy           # Numerical operations
pip install pytest          # Unit testing
pip install python-dotenv   # Environment variables
pip install openpyxl        # Excel operations
pip install sqlalchemy      # ORM (optional)
```

**ODBC Driver:**
- ODBC Driver 17 for SQL Server (or later)
- Download: https://docs.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server
- Purpose: Python-SQL Server connectivity

**IDE/Editor (Choose One):**
- Visual Studio Code (Recommended)
  - Download: https://code.visualstudio.com/
  - Extensions: Python, Pylance, SQL Server (mssql)
  
- PyCharm Community Edition
  - Download: https://www.jetbrains.com/pycharm/download/
  
- Jupyter Notebook
  - Install: `pip install jupyter`
  - Purpose: Data exploration, ad-hoc analysis

---

### 3. PySpark (Optional - For Scale)

**Azure Databricks:**
- Portal: https://portal.azure.com
- Purpose: Large-scale data processing (10M+ records)
- Cost: Pay-as-you-go
- When to use: Phase 5 (Performance Optimization)

**Local PySpark (Alternative):**
```bash
pip install pyspark
```
- Purpose: Learn PySpark locally before cloud
- Limitations: Performance limited by local resources

---

### 4. Business Intelligence

**Power BI Desktop:**
- Version: Latest
- Download: https://powerbi.microsoft.com/desktop/
- Purpose: Dashboard development, reporting
- Free: Desktop version
- Paid: Power BI Pro/Premium for sharing

**Power BI Service:**
- Portal: https://app.powerbi.com/
- Purpose: Publish and share dashboards
- Cost: Power BI Pro license ($10/user/month)
- Free: 60-day trial available

---

### 5. Version Control

**Git:**
- Download: https://git-scm.com/downloads
- Purpose: Version control for code and SQL scripts

**GitHub Account:**
- Sign up: https://github.com/
- Purpose: Remote repository, collaboration
- Free: Public and private repositories

**Git Client (Optional):**
- GitHub Desktop: https://desktop.github.com/
- GitKraken: https://www.gitkraken.com/
- SourceTree: https://www.sourcetreeapp.com/

---

### 6. Documentation Tools

**Markdown Editor (Choose One):**
- VS Code (built-in markdown preview)
- Typora: https://typora.io/
- Mark Text: https://github.com/marktext/marktext

**Diagram Tools:**
- draw.io (diagrams.net): https://app.diagrams.net/
- Lucidchart: https://www.lucidchart.com/
- Mermaid (markdown-based): https://mermaid-js.github.io/

---

## Hardware Requirements

### Minimum Specifications

**For Local Development (SQL Server Express + Python):**
- CPU: Dual-core processor (2 GHz or faster)
- RAM: 8 GB
- Storage: 20 GB free space
- OS: Windows 10/11, Linux, macOS

**Recommended Specifications:**
- CPU: Quad-core processor (2.5 GHz or faster)
- RAM: 16 GB
- Storage: 50 GB SSD
- OS: Windows 10/11 (for SSMS native support)

**For Production/Scale (With Databricks):**
- Cloud resources (Azure subscription)
- No local hardware requirements beyond development machine

---

## Cloud Resources (Optional)

### Azure Subscription

**What You Need:**
- Azure account: https://portal.azure.com
- Credit card for pay-as-you-go (or student/trial credits)

**Resources:**
1. **Azure SQL Database** (Alternative to local SQL Server)
   - Basic tier: ~$5/month
   - Standard tier: ~$30-100/month
   - DTU-based or vCore-based

2. **Azure Databricks** (For scale)
   - Standard tier: ~$0.40/DBU
   - Usage-based pricing
   - Needed for Phase 5 only

3. **Azure Storage Account**
   - General Purpose v2
   - ~$0.02/GB/month
   - Purpose: Backup, data lake (if needed)

**Estimated Monthly Cost:**
- MVP (Phases 1-3): $0 (local SQL Server)
- With Azure SQL: $5-30/month
- With Databricks (Phase 5): $50-200/month

**Free Tiers:**
- Azure Free Account: $200 credit for 30 days
- Student Account: $100 credit (no credit card required)

---

## Project Folder Structure

```
EFPF/
├── .git/                          # Git repository
├── .venv/                         # Python virtual environment
├── .kiro/
│   └── specs/
│       └── efpf-platform.md       # Main specification
├── docs/
│   ├── PRD_EFPF.md               # Product requirements
│   ├── BRD_EFPF.md               # Business requirements
│   ├── SSMS_SETUP_GUIDE.md       # SSMS setup instructions
│   ├── PROJECT_REQUIREMENTS.md    # This file
│   └── diagrams/
│       ├── ARCHITECTURE.md       # Architecture diagrams
│       └── LEARNING_PATH.md      # Learning roadmap
├── sql/
│   ├── 01_master_data_schema.sql
│   ├── 02_master_data_sample.sql
│   ├── 03_plan_version_schema.sql
│   ├── 04_target_setting_schema.sql
│   ├── 05_planning_schema.sql
│   ├── 06_forecasting_schema.sql
│   ├── 07_audit_schema.sql
│   ├── 08_stored_procedures/
│   ├── 09_functions/
│   └── 10_triggers/
├── src/
│   ├── __init__.py
│   ├── database/
│   │   ├── connection.py
│   │   └── transaction_manager.py
│   ├── master_data.py
│   ├── target_setting.py
│   ├── planning.py
│   ├── forecasting.py
│   ├── sync/
│   │   ├── snapshot.py
│   │   └── hierarchy_sync.py
│   ├── validators/
│   │   ├── composite_key_validator.py
│   │   └── validation_engine.py
│   └── audit/
│       └── audit_logger.py
├── tests/
│   ├── test_master_data.py
│   ├── test_target_setting.py
│   ├── test_planning.py
│   └── test_sync.py
├── notebooks/
│   ├── data_exploration.ipynb
│   ├── sync_testing.ipynb
│   └── performance_benchmark.ipynb
├── powerbi/
│   ├── EFPF_SemanticModel.pbix
│   └── measures.dax
├── data/
│   ├── sample_data/
│   └── test_data/
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore rules
├── requirements.txt           # Python dependencies
├── README.md                  # Project overview
└── setup.py                   # Package setup
```

---

## Installation Checklist

### Phase 1 Setup (Foundation)

**Week 1:**
- [ ] Install SQL Server Express/Developer
- [ ] Install SQL Server Management Studio (SSMS)
- [ ] Create EFPF database in SSMS
- [ ] Install Python 3.9+
- [ ] Create Python virtual environment
- [ ] Install ODBC Driver for SQL Server
- [ ] Install Python packages (requirements.txt)
- [ ] Test Python-SQL Server connection
- [ ] Install Visual Studio Code
- [ ] Install VS Code extensions (Python, SQL)
- [ ] Install Git
- [ ] Create GitHub account and repository
- [ ] Clone repository locally

**Week 2:**
- [ ] Install Power BI Desktop
- [ ] Sign up for Power BI Service (trial)
- [ ] Install diagram tool (draw.io)
- [ ] Create project folder structure
- [ ] Verify all tools working
- [ ] Complete TASK-1.1 (Project Setup)

### Phase 2-4 Setup (Intermediate/Advanced)

**As Needed:**
- [ ] Install pytest for testing
- [ ] Install Jupyter Notebook for data exploration
- [ ] Set up GitHub Actions for CI/CD (optional)

### Phase 5 Setup (Scale)

**When Ready:**
- [ ] Create Azure account
- [ ] Set up Azure Databricks workspace
- [ ] Configure Azure SQL Database (if migrating from local)
- [ ] Set up Power BI Premium (if needed)

---

## Learning Resources

### SQL Server & SSMS
- Official Docs: https://docs.microsoft.com/en-us/sql/
- W3Schools SQL: https://www.w3schools.com/sql/
- SQLBolt: https://sqlbolt.com/
- SSMS Tutorial: https://docs.microsoft.com/en-us/sql/ssms/tutorials/

### Python & pyodbc
- Python.org: https://docs.python.org/3/
- pyodbc Wiki: https://github.com/mkleehammer/pyodbc/wiki
- pandas Docs: https://pandas.pydata.org/docs/
- Real Python: https://realpython.com/

### PySpark
- Official Docs: https://spark.apache.org/docs/latest/api/python/
- Databricks Learning: https://www.databricks.com/learn
- PySpark Tutorial: https://sparkbyexamples.com/

### Power BI
- Microsoft Learn: https://docs.microsoft.com/en-us/power-bi/
- DAX Guide: https://dax.guide/
- SQLBI: https://www.sqlbi.com/

### Data Engineering Concepts
- Kimball Dimensional Modeling: https://www.kimballgroup.com/
- Data Warehouse Toolkit (Book)
- Martin Fowler's Patterns: https://martinfowler.com/eaaCatalog/

---

## Estimated Costs

### Free Setup (Recommended for Resume Project)
- SQL Server Express: Free
- SSMS: Free
- Python: Free
- VS Code: Free
- Git/GitHub: Free
- Power BI Desktop: Free
- **Total: $0**

### Cloud Setup (Optional)
- Azure SQL Basic: $5/month
- Power BI Pro: $10/user/month
- Azure Databricks (Phase 5): $50-200/month
- **Total: $15-215/month**

### Time Investment
- **Phase 1 (Foundation):** 4 weeks, 10-15 hours/week
- **Phase 2 (Intermediate):** 4 weeks, 10-15 hours/week
- **Phase 3 (Advanced):** 6 weeks, 15-20 hours/week
- **Phase 4 (Staff-Level):** 6 weeks, 15-20 hours/week
- **Phase 5 (Principal-Level):** 10 weeks, 20+ hours/week
- **Total:** ~30 weeks, 400-600 hours

---

## Resume Value

### Skills Gained
✅ SQL Server database design and administration  
✅ T-SQL programming (stored procedures, functions, triggers)  
✅ Python data engineering (pandas, pyodbc)  
✅ PySpark for large-scale data processing  
✅ Power BI dashboard development  
✅ Data validation and quality frameworks  
✅ Transaction management and concurrency  
✅ Performance optimization and tuning  
✅ System architecture and design  
✅ Version control with Git  

### Project Highlights for Resume
- **Built enterprise financial planning platform** handling 10M+ records
- **Designed and implemented** SQL Server database with 15+ tables
- **Engineered hierarchy synchronization system** with 99%+ accuracy
- **Optimized performance** from 2 hours to 15 minutes (87% improvement)
- **Developed Power BI dashboards** with <5 second refresh times
- **Implemented comprehensive audit framework** with full change tracking

---

## Support & Community

**EFPF Project:**
- GitHub: [Your repository URL]
- Issues: [Your repository]/issues
- Discussions: [Your repository]/discussions

**General Help:**
- Stack Overflow: https://stackoverflow.com/
- SQL Server Central: https://www.sqlservercentral.com/
- Reddit r/SQL: https://www.reddit.com/r/SQL/
- Reddit r/dataengineering: https://www.reddit.com/r/dataengineering/

---

**Document Version:** 1.0  
**Last Updated:** June 18, 2026  
**Next Review:** As needed per phase completion
