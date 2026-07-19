# 🔧 Delta Lake Upload Troubleshooting Guide

## 🚨 Common Issues & Solutions

Based on your screenshot, I can see these files are failing:
- ❌ applications_20260615.csv (0 B / 152 KB)
- ❌ departments_20260615.csv (0 B / 185 KB)
- ❌ employees_20260618.csv (0 B / 1 MB)
- ❌ geography_Q2_2026.csv (0 B / 1001 KB)
- ❌ internal_orders_20260618.csv (0 B / 2 MB)

---

## 🔍 Root Causes & Fixes

### **Issue 1: File Encoding Problems** (Most Common)

**Problem:** CSV files with special characters or wrong encoding

**Solution:**
```python
# Re-save CSV files with UTF-8 encoding
import pandas as pd

# Read and re-save with proper encoding
files_to_fix = [
    'data/bronze/applications_20260615.csv',
    'data/bronze/departments_20260615.csv',
    'data/bronze/employees_20260618.csv',
    'data/bronze/geography_Q2_2026.csv',
    'data/bronze/internal_orders_20260618.csv'
]

for file in files_to_fix:
    try:
        # Read with different encodings
        df = pd.read_csv(file, encoding='utf-8-sig')
        # Save with clean UTF-8
        df.to_csv(file, index=False, encoding='utf-8')
        print(f"✅ Fixed: {file}")
    except Exception as e:
        print(f"❌ Error with {file}: {e}")
```

---

### **Issue 2: Column Name Issues**

**Problem:** Column names with special characters, spaces, or starting with numbers

**Solution:**
```python
import pandas as pd
import re

def clean_column_names(df):
    """Clean column names for Delta Lake compatibility"""
    df.columns = df.columns.str.strip()  # Remove leading/trailing spaces
    df.columns = df.columns.str.replace(' ', '_')  # Replace spaces with underscores
    df.columns = df.columns.str.replace('[^A-Za-z0-9_]', '', regex=True)  # Remove special chars
    df.columns = df.columns.str.replace('^[0-9]', 'col_', regex=True)  # Fix columns starting with numbers
    return df

# Fix all CSV files
for file in files_to_fix:
    df = pd.read_csv(file)
    df = clean_column_names(df)
    df.to_csv(file, index=False, encoding='utf-8')
    print(f"✅ Cleaned columns: {file}")
```

---

### **Issue 3: Data Type Issues**

**Problem:** Mixed data types in columns or null values causing issues

**Solution:**
```python
import pandas as pd
import numpy as np

def fix_data_types(df):
    """Fix data type issues for Delta Lake"""
    for col in df.columns:
        # Convert object columns with numbers to proper numeric types
        if df[col].dtype == 'object':
            try:
                # Try to convert to numeric
                df[col] = pd.to_numeric(df[col], errors='ignore')
            except:
                pass
        
        # Replace NaN with None for Delta Lake
        if df[col].dtype == 'float64':
            df[col] = df[col].replace({np.nan: None})
    
    return df

# Fix data types
for file in files_to_fix:
    df = pd.read_csv(file)
    df = fix_data_types(df)
    df.to_csv(file, index=False, encoding='utf-8')
    print(f"✅ Fixed data types: {file}")
```

---

### **Issue 4: File Size / Memory Issues**

**Problem:** Large files causing memory or timeout issues

**Solution:**
```python
# Split large files into smaller chunks
import pandas as pd

def split_large_file(file_path, chunk_size=500000):
    """Split large CSV into smaller files"""
    df = pd.read_csv(file_path)
    
    if len(df) > chunk_size:
        num_chunks = (len(df) // chunk_size) + 1
        file_base = file_path.replace('.csv', '')
        
        for i in range(num_chunks):
            start_idx = i * chunk_size
            end_idx = min((i + 1) * chunk_size, len(df))
            chunk = df.iloc[start_idx:end_idx]
            
            chunk_file = f"{file_base}_part_{i+1:03d}.csv"
            chunk.to_csv(chunk_file, index=False, encoding='utf-8')
            print(f"✅ Created: {chunk_file} ({len(chunk)} rows)")
    else:
        print(f"✅ File size OK: {file_path}")

# Split large files
split_large_file('data/bronze/employees_20260618.csv')
split_large_file('data/bronze/internal_orders_20260618.csv')
```

---

### **Issue 5: Databricks Upload Path Issues**

**Problem:** Incorrect target path or permissions

**Solution - Upload via Databricks UI:**

1. **Check your path:**
   - Use: `/FileStore/tables/` (not `/Lakehouse_Bronze/`)
   - Or use: `/mnt/` if you have mounted storage

2. **Upload smaller batches:**
   - Don't upload all files at once
   - Upload 2-3 files at a time

3. **Use Databricks File System (DBFS):**
   ```python
   # In Databricks notebook
   
   # Upload files to DBFS first
   # Then convert to Delta table
   
   df = spark.read.csv('/FileStore/tables/departments_20260615.csv', header=True, inferSchema=True)
   
   # Write as Delta table
   df.write.format('delta').mode('overwrite').save('/delta/bronze/departments')
   
   # Or create table
   df.write.format('delta').mode('overwrite').saveAsTable('bronze_departments')
   ```

---

### **Issue 6: Schema Mismatch**

**Problem:** Existing table has different schema than new data

**Solution:**
```python
# In Databricks notebook

# Option 1: Overwrite mode (deletes existing data)
df.write.format('delta').mode('overwrite').saveAsTable('bronze_departments')

# Option 2: Merge schema (add new columns)
df.write.format('delta').mode('append').option('mergeSchema', 'true').saveAsTable('bronze_departments')

# Option 3: Drop and recreate table
spark.sql("DROP TABLE IF EXISTS bronze_departments")
df.write.format('delta').mode('overwrite').saveAsTable('bronze_departments')
```

---

## 🛠️ Complete Fix Script

Run this script to fix all common issues:

```python
"""
Complete CSV Cleanup for Delta Lake Upload
Run this before uploading to Databricks
"""

import pandas as pd
import numpy as np
import re
import os

def clean_column_names(df):
    """Clean column names for Delta Lake"""
    df.columns = df.columns.str.strip()
    df.columns = df.columns.str.replace(' ', '_')
    df.columns = df.columns.str.replace('[^A-Za-z0-9_]', '', regex=True)
    df.columns = df.columns.str.replace('^[0-9]', 'col_', regex=True)
    return df

def fix_data_types(df):
    """Fix data type issues"""
    for col in df.columns:
        if df[col].dtype == 'object':
            try:
                df[col] = pd.to_numeric(df[col], errors='ignore')
            except:
                pass
        
        if df[col].dtype == 'float64':
            df[col] = df[col].replace({np.nan: None})
    
    return df

def fix_csv_file(file_path):
    """Complete fix for a single CSV file"""
    print(f"\n🔧 Processing: {file_path}")
    
    try:
        # Read with multiple encoding attempts
        encodings = ['utf-8', 'utf-8-sig', 'latin-1', 'cp1252']
        df = None
        
        for encoding in encodings:
            try:
                df = pd.read_csv(file_path, encoding=encoding)
                print(f"  ✅ Read with {encoding} encoding")
                break
            except:
                continue
        
        if df is None:
            print(f"  ❌ Could not read file with any encoding")
            return False
        
        # Clean column names
        df = clean_column_names(df)
        print(f"  ✅ Cleaned column names")
        
        # Fix data types
        df = fix_data_types(df)
        print(f"  ✅ Fixed data types")
        
        # Remove any completely empty rows
        df = df.dropna(how='all')
        print(f"  ✅ Removed empty rows")
        
        # Save with clean UTF-8
        df.to_csv(file_path, index=False, encoding='utf-8')
        print(f"  ✅ Saved with UTF-8 encoding")
        print(f"  📊 Final: {len(df)} rows, {len(df.columns)} columns")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return False

# Files that are failing
failing_files = [
    'data/bronze/applications_20260615.csv',
    'data/bronze/departments_20260615.csv',
    'data/bronze/employees_20260618.csv',
    'data/bronze/geography_Q2_2026.csv',
    'data/bronze/internal_orders_20260618.csv'
]

print("="*80)
print("🔧 Fixing CSV Files for Delta Lake Upload")
print("="*80)

success_count = 0
for file in failing_files:
    if os.path.exists(file):
        if fix_csv_file(file):
            success_count += 1
    else:
        print(f"\n⚠️  File not found: {file}")

print("\n" + "="*80)
print(f"✅ Fixed {success_count}/{len(failing_files)} files")
print("="*80)
print("\n📤 Now try uploading to Delta Lake again!")
```

---

## 🎯 Step-by-Step Upload Process

### **Method 1: Upload via Databricks UI (Easiest)**

1. **Fix files first:**
   ```bash
   python fix_csv_files.py
   ```

2. **In Databricks:**
   - Click "Data" → "Create Table"
   - Choose "Upload File"
   - Select FIXED CSV files
   - Upload to `/FileStore/tables/`
   - Click "Create Table"

3. **Convert to Delta:**
   ```python
   # In Databricks notebook
   df = spark.read.csv('/FileStore/tables/departments_20260615.csv', header=True, inferSchema=True)
   df.write.format('delta').mode('overwrite').saveAsTable('bronze_departments')
   ```

---

### **Method 2: Upload via Databricks CLI**

1. **Install Databricks CLI:**
   ```bash
   pip install databricks-cli
   ```

2. **Configure:**
   ```bash
   databricks configure --token
   ```

3. **Upload:**
   ```bash
   databricks fs cp data/bronze/departments_20260615.csv dbfs:/FileStore/tables/
   ```

4. **Create Delta table in notebook:**
   ```python
   df = spark.read.csv('/FileStore/tables/departments_20260615.csv', header=True, inferSchema=True)
   df.write.format('delta').mode('overwrite').saveAsTable('bronze_departments')
   ```

---

### **Method 3: Upload via Python (Databricks Connect)**

```python
from databricks.sdk import WorkspaceClient

# Initialize client
w = WorkspaceClient()

# Upload file
with open('data/bronze/departments_20260615.csv', 'rb') as f:
    w.dbfs.upload('/FileStore/tables/departments_20260615.csv', f)

print("✅ File uploaded!")
```

---

## 🐛 Specific Error Messages

### **Error: "Invalid character in column name"**
```python
# Fix: Remove special characters from column names
df.columns = df.columns.str.replace('[^A-Za-z0-9_]', '', regex=True)
```

### **Error: "Schema mismatch"**
```python
# Fix: Use mergeSchema option
df.write.format('delta').mode('append').option('mergeSchema', 'true').save('/delta/table')
```

### **Error: "File encoding issue"**
```python
# Fix: Re-save with UTF-8
df = pd.read_csv(file, encoding='latin-1')
df.to_csv(file, index=False, encoding='utf-8')
```

### **Error: "Timeout" or "Upload failed"**
```python
# Fix: Split into smaller files
chunk_size = 100000  # 100K rows per file
for i, chunk in enumerate(pd.read_csv(file, chunksize=chunk_size)):
    chunk.to_csv(f'file_part_{i}.csv', index=False)
```

---

## 📋 Quick Checklist

Before uploading to Delta Lake:

- [ ] Clean column names (no spaces, special chars)
- [ ] Fix encoding (UTF-8)
- [ ] Remove empty rows
- [ ] Fix data types
- [ ] Test with small sample first
- [ ] Upload to correct path (`/FileStore/tables/`)
- [ ] Convert to Delta format after upload
- [ ] Verify table created successfully

---

## 🎯 Recommended Approach

**Instead of uploading CSV to Lakehouse directly:**

1. **Upload to DBFS first:**
   ```
   /FileStore/tables/your_file.csv
   ```

2. **Read in notebook:**
   ```python
   df = spark.read.csv('/FileStore/tables/your_file.csv', header=True, inferSchema=True)
   ```

3. **Write as Delta table:**
   ```python
   df.write.format('delta').mode('overwrite').saveAsTable('bronze_your_table')
   ```

4. **Verify:**
   ```python
   spark.sql("SELECT COUNT(*) FROM bronze_your_table").show()
   ```

---

## 💡 Pro Tips

1. **Start small:** Test with 1 file first
2. **Use Parquet:** Convert CSV to Parquet locally, then upload
3. **Batch upload:** Don't upload all files at once
4. **Check logs:** Look at Databricks logs for specific errors
5. **Use Delta Live Tables:** For production pipelines

---

## 🆘 Still Not Working?

### **Option A: Convert to Parquet First (Recommended)**

```python
import pandas as pd

# Convert CSV to Parquet locally
csv_files = [
    'data/bronze/departments_20260615.csv',
    'data/bronze/employees_20260618.csv',
    # ... other files
]

for csv_file in csv_files:
    df = pd.read_csv(csv_file)
    parquet_file = csv_file.replace('.csv', '.parquet')
    df.to_parquet(parquet_file, index=False, engine='pyarrow')
    print(f"✅ Converted: {parquet_file}")

# Now upload Parquet files to Databricks (much more reliable!)
```

Then upload .parquet files to Databricks!

---

### **Option B: Use Databricks Autoloader**

```python
# In Databricks notebook
# Autoloader automatically handles schema issues

spark.readStream.format("cloudFiles") \
    .option("cloudFiles.format", "csv") \
    .option("cloudFiles.schemaLocation", "/mnt/schema/") \
    .option("header", "true") \
    .load("/mnt/raw/") \
    .writeStream \
    .format("delta") \
    .option("checkpointLocation", "/mnt/checkpoint/") \
    .table("bronze_data")
```

---

## 📞 Next Steps

1. **Run the fix script above**
2. **Try uploading 1 file first**
3. **Check Databricks logs for specific error**
4. **Share the error message if still failing**

---

**Good luck! Let me know the specific error message if it still fails! 🚀**
