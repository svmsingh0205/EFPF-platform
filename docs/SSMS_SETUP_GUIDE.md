# SQL Server Management Studio (SSMS) Setup Guide

## EFPF Platform - Database Development Environment

---

## Prerequisites

Before installing SSMS, you need SQL Server installed:

### Option 1: SQL Server Express (Free, Recommended for Learning)
- **Best for:** Local development, learning, resume projects
- **Limitations:** 10 GB database size limit, 1 GB memory limit
- **Download:** https://www.microsoft.com/en-us/sql-server/sql-server-downloads

### Option 2: SQL Server Developer Edition (Free)
- **Best for:** Full-featured local development
- **Limitations:** Non-production use only
- **Features:** All Enterprise features available
- **Download:** Same link as Express

### Option 3: Azure SQL Database (Paid)
- **Best for:** Cloud-based development, production
- **Cost:** Pay-as-you-go pricing
- **Portal:** https://portal.azure.com

---

## Step 1: Install SQL Server

### For Windows:

1. **Download SQL Server 2019/2022**
   - Visit: https://www.microsoft.com/en-us/sql-server/sql-server-downloads
   - Choose "Express" or "Developer" edition

2. **Run the Installer**
   - Select "Basic" installation type
   - Accept license terms
   - Choose installation location
   - Wait for installation to complete

3. **Note Connection String**
   - Default instance: `localhost` or `(localdb)\MSSQLLocalDB`
   - Named instance: `localhost\SQLEXPRESS`

### Verify Installation:
```powershell
# Check SQL Server service status
Get-Service MSSQL*
```

---

## Step 2: Install SQL Server Management Studio (SSMS)

### Download and Install SSMS

1. **Download SSMS**
   - Visit: https://docs.microsoft.com/en-us/sql/ssms/download-sql-server-management-studio-ssms
   - Current version: SSMS 19 or later
   - File size: ~600 MB

2. **Run the Installer**
   - Execute `SSMS-Setup-ENU.exe`
   - Click "Install"
   - Wait 10-15 minutes for installation
   - Restart if prompted

3. **Verify Installation**
   - Look for "Microsoft SQL Server Management Studio" in Start Menu
   - Version should be 19.x or later

---

## Step 3: Connect to SQL Server

### First Connection

1. **Launch SSMS**
   - Open from Start Menu

2. **Connection Dialog**
   ```
   Server type: Database Engine
   Server name: localhost  OR  localhost\SQLEXPRESS  OR  (localdb)\MSSQLLocalDB
   Authentication: Windows Authentication (recommended)
   ```

3. **Click "Connect"**
   - You should see "Object Explorer" on the left
   - Expand your server name to see "Databases" folder

### Connection String Formats:

**Windows Authentication:**
```
Server=localhost;Database=EFPF;Integrated Security=True;
```

**SQL Server Authentication:**
```
Server=localhost;Database=EFPF;User Id=sa;Password=YourPassword;
```

**Azure SQL Database:**
```
Server=your-server.database.windows.net;Database=EFPF;User Id=admin;Password=YourPassword;
```

---

## Step 4: Create EFPF Database

### Using SSMS GUI:

1. **In Object Explorer:**
   - Right-click "Databases"
   - Select "New Database..."

2. **Database Name:**
   - Enter: `EFPF`
   - Leave other settings as default
   - Click "OK"

### Using T-SQL Script:

```sql
-- Create EFPF database
CREATE DATABASE EFPF
GO

-- Switch to EFPF database
USE EFPF
GO

-- Verify creation
SELECT name, database_id, create_date
FROM sys.databases
WHERE name = 'EFPF'
GO
```

---

## Step 5: Configure SSMS for EFPF Development

### Set Default Database

1. **Object Explorer → right-click server → Properties**
2. **Connection Properties**
3. **Default database:** EFPF
4. **OK**

### Enable Mixed Authentication (Optional)

1. **Object Explorer → right-click server → Properties**
2. **Security page**
3. **Server authentication:**
   - Select "SQL Server and Windows Authentication mode"
4. **OK**
5. **Restart SQL Server service**

### Create Development User (Optional)

```sql
-- Create login
CREATE LOGIN efpf_dev WITH PASSWORD = 'DevPassword123!';
GO

-- Switch to EFPF database
USE EFPF;
GO

-- Create user
CREATE USER efpf_dev FOR LOGIN efpf_dev;
GO

-- Grant permissions
ALTER ROLE db_owner ADD MEMBER efpf_dev;
GO
```

---

## Step 6: SSMS Essential Features for EFPF

### 1. Query Editor

**Open New Query:**
- Toolbar: "New Query" button
- Shortcut: `Ctrl+N`
- Ensure "EFPF" is selected in database dropdown

**Execute Query:**
- Toolbar: "Execute" button
- Shortcut: `F5` or `Ctrl+E`

**Execute Selection:**
- Highlight specific SQL
- Press `F5`

### 2. Object Explorer

**Navigate Database:**
```
EFPF
├── Tables
│   └── dbo.Department
│       ├── Columns
│       ├── Keys
│       ├── Constraints
│       └── Indexes
├── Views
├── Stored Procedures
├── Functions
└── Security
```

**Script Objects:**
- Right-click table → "Script Table as" → "CREATE To" → "New Query Window"

### 3. Results Options

**Set Results to Grid (default):**
- `Ctrl+D`

**Set Results to Text:**
- `Ctrl+T`

**Configure Grid Options:**
- Tools → Options → Query Results → SQL Server → Results to Grid
- Check "Include column headers when copying or saving"

### 4. IntelliSense

**Auto-Complete:**
- Type table name and press `.` to see columns
- `Ctrl+Space` to trigger IntelliSense

**Refresh IntelliSense:**
- `Ctrl+Shift+R` (after creating new objects)

### 5. Execution Plan

**Show Estimated Execution Plan:**
- `Ctrl+L`

**Include Actual Execution Plan:**
- `Ctrl+M` (toggle on before executing)

---

## Step 7: Python Connection Setup

### Install pyodbc

```bash
pip install pyodbc
```

### Test Connection

```python
import pyodbc

# Connection string
conn_str = (
    "Driver={ODBC Driver 17 for SQL Server};"
    "Server=localhost;"
    "Database=EFPF;"
    "Trusted_Connection=yes;"
)

# Connect
conn = pyodbc.connect(conn_str)
cursor = conn.cursor()

# Test query
cursor.execute("SELECT @@VERSION")
row = cursor.fetchone()
print(row[0])

# Close
cursor.close()
conn.close()
```

### Common Connection Issues

**Issue 1: "Driver not found"**
```
Solution: Install ODBC Driver
Download: https://docs.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server
```

**Issue 2: "Login failed"**
```
Solution: Check authentication mode and user permissions
```

**Issue 3: "Server not found"**
```
Solution: Verify SQL Server service is running
Service name: SQL Server (MSSQLSERVER) or SQL Server (SQLEXPRESS)
```

---

## Step 8: Essential SSMS Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+N` | New query window |
| `F5` or `Ctrl+E` | Execute query |
| `Ctrl+R` | Toggle results pane |
| `Ctrl+L` | Show estimated execution plan |
| `Ctrl+M` | Include actual execution plan |
| `Ctrl+Shift+R` | Refresh IntelliSense |
| `Ctrl+K, Ctrl+C` | Comment selection |
| `Ctrl+K, Ctrl+U` | Uncomment selection |
| `Ctrl+Shift+F` | Format query |
| `Ctrl+]` | Go to matching brace |
| `F8` | Open Object Explorer |
| `Ctrl+U` | Change database |

---

## Step 9: Create EFPF Project Folder Structure

### In SSMS (Solution Explorer):

1. **View → Solution Explorer** (or `Ctrl+Alt+L`)
2. **Create New Project:**
   - File → New → Project
   - SQL Server Database Project
   - Name: EFPF

3. **Folder Structure:**
```
EFPF/
├── Tables/
├── Stored Procedures/
├── Functions/
├── Views/
├── Triggers/
└── Scripts/
    ├── 01_Master_Data_Schema.sql
    ├── 02_Transactional_Schema.sql
    └── 03_Sample_Data.sql
```

---

## Step 10: SSMS Best Practices for EFPF

### 1. Always Specify Database
```sql
USE EFPF;
GO
-- Your queries here
```

### 2. Use Transactions for Data Changes
```sql
BEGIN TRANSACTION;

-- Your INSERT/UPDATE/DELETE statements

-- If all good:
COMMIT;
-- If error:
-- ROLLBACK;
```

### 3. Script Out Schema Changes
- Tools → Options → SQL Server Object Explorer → Scripting
- Check "Generate script for dependent objects"

### 4. Regular Backups
```sql
-- Full backup
BACKUP DATABASE EFPF
TO DISK = 'C:\Backups\EFPF_Full.bak'
WITH FORMAT, INIT, NAME = 'Full Backup of EFPF';
```

### 5. Use Query Templates
- View → Template Explorer
- Save frequent queries as templates

---

## Troubleshooting

### SQL Server Service Not Running

**Windows Services:**
```powershell
# Check status
Get-Service MSSQLSERVER

# Start service
Start-Service MSSQLSERVER
```

**SQL Server Configuration Manager:**
- Search for "SQL Server Configuration Manager" in Start Menu
- SQL Server Services → SQL Server (MSSQLSERVER) → Right-click → Start

### Cannot Connect Remotely

1. **Enable TCP/IP:**
   - SQL Server Configuration Manager
   - SQL Server Network Configuration
   - Protocols for MSSQLSERVER
   - Right-click TCP/IP → Enable
   - Restart SQL Server service

2. **Firewall:**
```powershell
# Add firewall rule for SQL Server
New-NetFirewallRule -DisplayName "SQL Server" -Direction Inbound -Protocol TCP -LocalPort 1433 -Action Allow
```

---

## Next Steps

1. ✅ SQL Server installed
2. ✅ SSMS installed and configured
3. ✅ EFPF database created
4. ✅ Python connection tested

**Ready to proceed with:**
- TASK-1.2: Implement Master Data Tables
- Execute schema scripts in SSMS
- Test CRUD operations from Python

---

## Additional Resources

**Official Documentation:**
- SSMS: https://docs.microsoft.com/en-us/sql/ssms/
- T-SQL: https://docs.microsoft.com/en-us/sql/t-sql/
- pyodbc: https://github.com/mkleehammer/pyodbc/wiki

**EFPF Project:**
- Spec File: `.kiro/specs/efpf-platform.md`
- SQL Scripts: `sql/` folder
- Python Code: `src/` folder

---

**Document Version:** 1.0  
**Last Updated:** June 18, 2026  
**For:** EFPF Platform Development
