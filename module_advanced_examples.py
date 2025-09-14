#!/usr/bin/env python3
"""
Advanced examples for CSV Column Selector
"""

from csv_processor import CSVProcessor
import os
from pathlib import Path

# Directory for CSV files
CSV_DIR = 'csv_files'

def ensure_csv_dir():
    """Ensure csv_files directory exists"""
    if not os.path.exists(CSV_DIR):
        os.makedirs(CSV_DIR)

def example_1_basic_filtering():
    """Basic filtering example"""
    print("=== Basic Filtering ===")
    
    ensure_csv_dir()
    processor = CSVProcessor(os.path.join(CSV_DIR, 'example.csv'))
    
    # Filter to get only personal information
    result = processor.filter_columns(
        selected_columns=['name', 'surname', 'age'],
        output_file=os.path.join(CSV_DIR, 'basic_filtered.csv')
    )
    
    print(f"Filtered {result['rows']} rows with {result['selected_columns']} columns")
    return result

def example_2_conditional_filtering():
    """Conditional column selection based on criteria"""
    print("\n=== Conditional Filtering ===")
    
    processor = CSVProcessor(os.path.join(CSV_DIR, 'example.csv'))
    columns = processor.get_columns()
    
    # Select columns that don't contain numbers in names
    text_columns = [col for col in columns if not any(char.isdigit() for char in col)]
    print(f"Text columns: {text_columns}")
    
    result = processor.filter_columns(
        selected_columns=text_columns,
        output_file=os.path.join(CSV_DIR, 'text_only.csv')
    )
    
    return result

def example_3_data_validation():
    """Validate data before processing"""
    print("\n=== Data Validation ===")
    
    processor = CSVProcessor(os.path.join(CSV_DIR, 'example.csv'))
    
    # Load sample to check data quality
    sample_df = processor.load_csv(nrows=5)
    print(f"Sample data shape: {sample_df.shape}")
    print(f"Data types:\n{sample_df.dtypes}")
    
    # Get numeric columns
    numeric_columns = []
    for col in sample_df.columns:
        try:
            sample_df[col].astype(float)
            numeric_columns.append(col)
        except:
            pass
    
    print(f"Numeric columns: {numeric_columns}")
    
    if numeric_columns:
        result = processor.filter_columns(
            selected_columns=numeric_columns,
            output_file=os.path.join(CSV_DIR, 'numeric_data.csv')
        )
        return result

def example_4_batch_processing():
    """Process multiple column sets"""
    print("\n=== Batch Processing ===")
    
    processor = CSVProcessor(os.path.join(CSV_DIR, 'example.csv'))
    
    # Define different data views
    data_views = {
        'demographics': ['name', 'surname', 'age'],
        'contact_info': ['name', 'surname', 'number'],
        'geographic': ['name', 'city'],
        'professional': ['name', 'proffesion']  # Note: keeping original typo
    }
    
    results = {}
    for view_name, columns in data_views.items():
        try:
            result = processor.filter_columns(
                selected_columns=columns,
                output_file=os.path.join(CSV_DIR, f'view_{view_name}.csv'),
                show_progress=False
            )
            results[view_name] = result
            print(f"Created {view_name} view: {result['rows']} rows, {result['selected_columns']} columns")
        except Exception as e:
            print(f"Error creating {view_name}: {e}")
    
    return results

def example_5_column_analysis():
    """Analyze columns before filtering"""
    print("\n=== Column Analysis ===")
    
    processor = CSVProcessor(os.path.join(CSV_DIR, 'example.csv'))
    
    # Get file information
    file_info = processor.get_file_info()
    print(f"File: {file_info['file_name']}")
    print(f"Size: {file_info['size_mb']:.2f} MB")
    print(f"Columns: {file_info['columns_count']}")
    print(f"Estimated rows: {file_info['estimated_rows']:,}")
    
    # Analyze each column
    print("\nColumn analysis:")
    columns = processor.get_columns()
    for col in columns:
        try:
            stats = processor.get_column_stats(col, sample_size=100)
            print(f"  {col}:")
            print(f"    Type: {stats['data_type']}")
            print(f"    Unique: {stats['unique_count']}")
            print(f"    Nulls: {stats['null_count']}")
            if 'mean' in stats:
                print(f"    Mean: {stats['mean']:.2f}")
            print(f"    Sample: {stats['sample_values'][:3]}")
        except Exception as e:
            print(f"  {col}: Error analyzing - {e}")
    
    # Select columns with high uniqueness (good for identification)
    high_unique_columns = []
    for col in columns:
        try:
            stats = processor.get_column_stats(col)
            if stats['unique_count'] / stats['sample_size'] > 0.8:  # More than 80% unique
                high_unique_columns.append(col)
        except:
            pass
    
    print(f"\nHigh uniqueness columns: {high_unique_columns}")
    
    if high_unique_columns:
        result = processor.filter_columns(
            selected_columns=high_unique_columns,
            output_file=os.path.join(CSV_DIR, 'unique_identifiers.csv'),
            show_progress=False
        )
        print(f"Created unique_identifiers.csv with {result['rows']} rows")
        return result

def example_6_file_info_and_preview():
    """Demonstrate file information and preview capabilities"""
    print("\n=== File Information and Preview ===")
    
    processor = CSVProcessor(os.path.join(CSV_DIR, 'example.csv'))
    
    # Get detailed file information
    info = processor.get_file_info()
    print("File Information:")
    for key, value in info.items():
        if key == 'columns':
            print(f"  {key}: {len(value)} columns")
        else:
            print(f"  {key}: {value}")
    
    # Preview different amounts of data
    print(f"\nData preview (first 3 rows):")
    preview = processor.preview_data(nrows=3)
    print(preview.to_string())
    
    # Preview specific columns
    print(f"\nSpecific columns preview:")
    try:
        specific_preview = processor.preview_data(nrows=5, columns=['name', 'age'])
        print(specific_preview.to_string())
    except Exception as e:
        print(f"Error in specific preview: {e}")

def example_7_error_handling():
    """Demonstrate comprehensive error handling"""
    print("\n=== Error Handling ===")
    
    # Test various error conditions
    test_cases = [
        ('nonexistent_file.csv', ['name'], 'Should fail - file not found'),
        (os.path.join(CSV_DIR, 'example.csv'), ['invalid_column'], 'Should fail - column not found'),
        (os.path.join(CSV_DIR, 'example.csv'), [], 'Should fail - no columns selected'),
    ]
    
    for input_file, columns, description in test_cases:
        print(f"\nTesting: {description}")
        try:
            processor = CSVProcessor(input_file)
            result = processor.filter_columns(columns, os.path.join(CSV_DIR, 'test_output.csv'), show_progress=False)
            print(f"Unexpected success: {result}")
        except Exception as e:
            print(f"Expected error: {e}")
    
    # Test column statistics on invalid column
    print(f"\nTesting column stats on invalid column:")
    try:
        processor = CSVProcessor(os.path.join(CSV_DIR, 'example.csv'))
        stats = processor.get_column_stats('nonexistent_column')
        print(f"Unexpected success: {stats}")
    except Exception as e:
        print(f"Expected error: {e}")

def cleanup_files():
    """Clean up generated files"""
    print("\n=== Cleanup ===")
    
    generated_files = [
        # Files from advanced examples
        'basic_filtered.csv', 'text_only.csv', 'numeric_data.csv',
        'view_demographics.csv', 'view_contact_info.csv', 'view_geographic.csv', 'view_professional.csv',
        'unique_identifiers.csv', 'test_output.csv',
        # Files from simple examples
        'filtered_example.csv', 'contacts.csv', 'contact_info.csv', 
        'personal_info.csv', 'location_info.csv', 'work_info.csv'
    ]
    
    removed_count = 0
    for filename in generated_files:
        file_path = Path(CSV_DIR) / filename
        if file_path.exists():
            file_path.unlink()
            print(f"Removed: {filename}")
            removed_count += 1
    
    if removed_count == 0:
        print("No generated files found to remove.")
    else:
        print(f"Total files removed: {removed_count}")

def cleanup_all_generated_files():
    """Clean up all generated CSV files (keeping only example.csv)"""
    print("\n=== Cleanup All Generated Files ===")
    
    csv_dir_path = Path(CSV_DIR)
    if not csv_dir_path.exists():
        print("CSV directory doesn't exist.")
        return
    
    removed_count = 0
    for file_path in csv_dir_path.glob("*.csv"):
        if file_path.name != "example.csv":  # Keep the original example file
            file_path.unlink()
            print(f"Removed: {file_path.name}")
            removed_count += 1
    
    if removed_count == 0:
        print("No generated files found to remove.")
    else:
        print(f"Total files removed: {removed_count}")

def main():
    """Run all examples"""
    print("CSV Column Selector - Advanced Examples")
    print("=" * 50)
    
    try:
        example_1_basic_filtering()
        example_2_conditional_filtering()
        example_3_data_validation()
        example_4_batch_processing()
        example_5_column_analysis()
        example_6_file_info_and_preview()
        example_7_error_handling()
        
        print("\n" + "=" * 50)
        print("All examples completed!")
        
        # Ask user if they want to clean up
        cleanup_choice = input("\nClean up generated files? (y/n): ")
        if cleanup_choice.lower() in ['y', 'yes']:
            cleanup_files()
        
        # Additional option to clean ALL generated files
        cleanup_all_choice = input("\nClean up ALL generated files (keeping only example.csv)? (y/n): ")
        if cleanup_all_choice.lower() in ['y', 'yes']:
            cleanup_all_generated_files()
        
    except Exception as e:
        print(f"Error running examples: {e}")

if __name__ == "__main__":
    main()
