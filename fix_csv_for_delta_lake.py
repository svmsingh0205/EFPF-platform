"""
Quick Fix Script for Delta Lake Upload Issues
Run this before uploading CSV files to Databricks
"""

import pandas as pd
import numpy as np
import os
import sys

def clean_column_names(df):
    """Clean column names for Delta Lake compatibility"""
    # Remove leading/trailing spaces
    df.columns = df.columns.str.strip()
    
    # Replace spaces with underscores
    df.columns = df.columns.str.replace(' ', '_')
    
    # Remove special characters
    df.columns = df.columns.str.replace('[^A-Za-z0-9_]', '', regex=True)
    
    # Fix columns starting with numbers
    df.columns = ['col_' + col if col[0].isdigit() else col for col in df.columns]
    
    # Make lowercase (optional, but helps consistency)
    df.columns = df.columns.str.lower()
    
    return df

def fix_data_types(df):
    """Fix data type issues for Delta Lake"""
    for col in df.columns:
        # Handle object columns
        if df[col].dtype == 'object':
            # Try to convert to numeric if possible
            try:
                numeric_col = pd.to_numeric(df[col], errors='coerce')
                if not numeric_col.isna().all():
                    df[col] = numeric_col
            except:
                pass
        
        # Replace NaN with None for Delta Lake
        if df[col].dtype in ['float64', 'float32']:
            df[col] = df[col].replace({np.nan: None})
    
    return df

def fix_csv_file(file_path, output_dir=None):
    """Fix a single CSV file for Delta Lake upload"""
    
    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        return False
    
    print(f"\n🔧 Processing: {os.path.basename(file_path)}")
    
    try:
        # Try multiple encodings
        encodings = ['utf-8', 'utf-8-sig', 'latin-1', 'cp1252', 'iso-8859-1']
        df = None
        used_encoding = None
        
        for encoding in encodings:
            try:
                df = pd.read_csv(file_path, encoding=encoding)
                used_encoding = encoding
                print(f"  ✓ Read successfully with {encoding} encoding")
                break
            except Exception as e:
                continue
        
        if df is None:
            print(f"  ❌ Could not read file with any encoding")
            return False
        
        print(f"  ℹ Original: {len(df)} rows, {len(df.columns)} columns")
        
        # Show original column names
        print(f"  ℹ Original columns: {list(df.columns)[:5]}...")
        
        # Clean column names
        original_cols = df.columns.tolist()
        df = clean_column_names(df)
        print(f"  ✓ Cleaned column names")
        
        # Show new column names if changed
        if df.columns.tolist() != original_cols:
            print(f"  ℹ New columns: {list(df.columns)[:5]}...")
        
        # Fix data types
        df = fix_data_types(df)
        print(f"  ✓ Fixed data types")
        
        # Remove completely empty rows
        before_drop = len(df)
        df = df.dropna(how='all')
        if len(df) < before_drop:
            print(f"  ✓ Removed {before_drop - len(df)} empty rows")
        
        # Remove duplicate rows
        before_dup = len(df)
        df = df.drop_duplicates()
        if len(df) < before_dup:
            print(f"  ✓ Removed {before_dup - len(df)} duplicate rows")
        
        # Determine output path
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)
            output_path = os.path.join(output_dir, os.path.basename(file_path))
        else:
            # Overwrite original
            output_path = file_path
        
        # Save with clean UTF-8
        df.to_csv(output_path, index=False, encoding='utf-8')
        print(f"  ✓ Saved: {output_path}")
        print(f"  ✓ Final: {len(df)} rows, {len(df.columns)} columns")
        print(f"  ✓ File size: {os.path.getsize(output_path) / 1024:.1f} KB")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main function to fix CSV files"""
    
    print("=" * 80)
    print("🔧 CSV File Fixer for Delta Lake Upload")
    print("=" * 80)
    
    # Files from your screenshot that are failing
    failing_files = [
        'applications_20260615.csv',
        'departments_20260615.csv',
        'employees_20260618.csv',
        'geography_Q2_2026.csv',
        'internal_orders_20260618.csv'
    ]
    
    # Try to find these files in common locations
    search_dirs = [
        'data/bronze',
        'data',
        '.'
    ]
    
    files_to_process = []
    
    print("\n📂 Searching for files...")
    for filename in failing_files:
        found = False
        for search_dir in search_dirs:
            file_path = os.path.join(search_dir, filename)
            if os.path.exists(file_path):
                files_to_process.append(file_path)
                print(f"  ✓ Found: {file_path}")
                found = True
                break
        
        if not found:
            print(f"  ⚠ Not found: {filename}")
    
    if not files_to_process:
        print("\n❌ No files found to process!")
        print("\nUsage:")
        print("  1. Place this script in your project root")
        print("  2. Make sure your CSV files are in data/bronze/ folder")
        print("  3. Run: python fix_csv_for_delta_lake.py")
        print("\nOr specify files manually:")
        print("  python fix_csv_for_delta_lake.py file1.csv file2.csv")
        return
    
    # Process files
    print("\n" + "=" * 80)
    print(f"📋 Processing {len(files_to_process)} files")
    print("=" * 80)
    
    success_count = 0
    failed_files = []
    
    for file_path in files_to_process:
        if fix_csv_file(file_path):
            success_count += 1
        else:
            failed_files.append(file_path)
    
    # Summary
    print("\n" + "=" * 80)
    print("📊 SUMMARY")
    print("=" * 80)
    print(f"✅ Successfully fixed: {success_count}/{len(files_to_process)} files")
    
    if failed_files:
        print(f"\n❌ Failed files:")
        for f in failed_files:
            print(f"   - {f}")
    
    print("\n" + "=" * 80)
    
    if success_count == len(files_to_process):
        print("🎉 All files fixed successfully!")
        print("\n📤 Next steps:")
        print("   1. Go to Databricks")
        print("   2. Upload these fixed files to /FileStore/tables/")
        print("   3. Create Delta tables from uploaded files")
        print("\nExample Databricks code:")
        print("   df = spark.read.csv('/FileStore/tables/departments_20260615.csv', header=True)")
        print("   df.write.format('delta').mode('overwrite').saveAsTable('bronze_departments')")
    else:
        print("⚠️  Some files could not be fixed. Check errors above.")
        print("   Try opening the failed files in Excel and re-saving as CSV (UTF-8)")
    
    print("=" * 80)

if __name__ == "__main__":
    # Check if files provided as arguments
    if len(sys.argv) > 1:
        print("=" * 80)
        print("🔧 Processing files from command line arguments")
        print("=" * 80)
        
        success = 0
        for file_path in sys.argv[1:]:
            if fix_csv_file(file_path):
                success += 1
        
        print(f"\n✅ Fixed {success}/{len(sys.argv)-1} files")
    else:
        main()
