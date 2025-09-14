#!/usr/bin/env python3
"""
Cleanup script for CSV Column Selector
Removes all generated CSV files, keeping only example.csv
"""

import os
from pathlib import Path

def cleanup_all_csv_files():
    """Remove all generated CSV files from csv_files directory"""
    csv_dir = Path('csv_files')
    
    if not csv_dir.exists():
        print("CSV directory doesn't exist.")
        return
    
    print("CSV Column Selector - Cleanup Tool")
    print("=" * 40)
    print(f"Cleaning directory: {csv_dir.absolute()}")
    
    # List all CSV files
    csv_files = list(csv_dir.glob("*.csv"))
    if not csv_files:
        print("No CSV files found.")
        return
    
    print(f"\nFound {len(csv_files)} CSV files:")
    for file_path in csv_files:
        print(f"  - {file_path.name}")
    
    # Ask for confirmation
    choice = input(f"\nRemove all files except 'example.csv'? (y/n): ")
    if choice.lower() not in ['y', 'yes']:
        print("Cleanup cancelled.")
        return
    
    # Remove files
    removed_count = 0
    for file_path in csv_files:
        if file_path.name != "example.csv":  # Keep the original example file
            try:
                file_path.unlink()
                print(f"✓ Removed: {file_path.name}")
                removed_count += 1
            except Exception as e:
                print(f"✗ Error removing {file_path.name}: {e}")
    
    print(f"\nCleanup completed!")
    print(f"Files removed: {removed_count}")
    if removed_count < len(csv_files) - 1:  # -1 for example.csv
        print(f"Files kept: example.csv")

def main():
    """Main function"""
    cleanup_all_csv_files()

if __name__ == "__main__":
    main()
