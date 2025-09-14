#!/usr/bin/env python3
"""
Example usage of CSV Column Selector as a Python module
"""

from csv_processor import CSVProcessor
import os

def main():
    """Demonstrate different ways to use CSVProcessor"""
    
    print("CSV Column Selector - Example Usage")
    print("=" * 50)
    
    # Ensure csv_files directory exists
    csv_dir = 'csv_files'
    if not os.path.exists(csv_dir):
        os.makedirs(csv_dir)
    
    # Example 1: Basic usage
    print("\n1. Basic Usage:")
    try:
        processor = CSVProcessor(os.path.join(csv_dir, 'example.csv'))
        
        # Show available columns
        columns = processor.get_columns()
        print(f"Available columns: {columns}")
        
        # Filter to include only name-related columns
        result = processor.filter_columns(
            selected_columns=['name', 'surname', 'age'],
            output_file=os.path.join(csv_dir, 'filtered_example.csv'),
            show_progress=True
        )
        
        print(f"\nOperation completed:")
        print(f"- Rows processed: {result['rows']:,}")
        print(f"- Input size: {result['input_size_mb']:.2f} MB")
        print(f"- Output size: {result['output_size_mb']:.2f} MB")
        print(f"- Columns: {result['selected_columns']} of {result['total_columns']}")
        
    except Exception as e:
        print(f"Error in basic usage: {e}")
    
    # Example 2: Error handling
    print("\n2. Error Handling:")
    try:
        processor = CSVProcessor(os.path.join(csv_dir, 'example.csv'))
        
        # Try to filter non-existent columns
        processor.filter_columns(['nonexistent_column'], os.path.join(csv_dir, 'output.csv'))
        
    except Exception as e:
        print(f"Expected error caught: {e}")
    
    # Example 3: Programmatic column selection
    print("\n3. Programmatic Column Selection:")
    try:
        processor = CSVProcessor(os.path.join(csv_dir, 'example.csv'))
        columns = processor.get_columns()
        
        # Select columns that contain certain keywords
        contact_columns = [col for col in columns if any(keyword in col.lower() 
                          for keyword in ['name', 'surname', 'number'])]
        
        print(f"Contact-related columns: {contact_columns}")
        
        if contact_columns:
            result = processor.filter_columns(
                selected_columns=contact_columns,
                output_file=os.path.join(csv_dir, 'contacts.csv'),
                show_progress=False
            )
            print(f"Contact file created with {result['rows']} rows")
        
    except Exception as e:
        print(f"Error in programmatic selection: {e}")
    
    # Example 4: Batch processing simulation
    print("\n4. Batch Processing Simulation:")
    try:
        # Simulate processing the same file with different column sets
        processor = CSVProcessor(os.path.join(csv_dir, 'example.csv'))
        
        column_sets = {
            'personal_info': ['name', 'surname', 'age'],
            'contact_info': ['name', 'surname', 'number'],
            'location_info': ['name', 'city'],
            'work_info': ['name', 'proffesion']  # Note: typo in original CSV
        }
        
        results = {}
        for set_name, columns in column_sets.items():
            try:
                result = processor.filter_columns(
                    selected_columns=columns,
                    output_file=os.path.join(csv_dir, f'{set_name}.csv'),
                    show_progress=False
                )
                results[set_name] = result
                print(f"Created {set_name}.csv with {result['rows']} rows")
            except Exception as e:
                print(f"Error creating {set_name}: {e}")
        
        # Summary
        if results:
            print(f"\nBatch processing summary:")
            total_output_size = sum(r['output_size_mb'] for r in results.values())
            print(f"- Files created: {len(results)}")
            print(f"- Total output size: {total_output_size:.2f} MB")
    
    except Exception as e:
        print(f"Error in batch processing: {e}")

    # Example 5: Using new features
    print("\n5. New Features Demonstration:")
    try:
        processor = CSVProcessor(os.path.join(csv_dir, 'example.csv'))
        
        # File information
        info = processor.get_file_info()
        print(f"File info: {info['size_mb']:.2f} MB, {info['columns_count']} columns")
        
        # Data preview
        preview = processor.preview_data(nrows=3)
        print(f"Preview shape: {preview.shape}")
        
        # Column statistics
        try:
            stats = processor.get_column_stats('age')
            print(f"Age column stats: mean={stats.get('mean', 'N/A')}, unique={stats['unique_count']}")
        except Exception as e:
            print(f"Column stats error: {e}")
    
    except Exception as e:
        print(f"Error in new features demo: {e}")

def cleanup_files():
    """Clean up generated files from simple examples"""
    print("\n=== Cleanup Simple Examples ===")
    
    csv_dir = 'csv_files'
    generated_files = [
        'filtered_example.csv', 'contacts.csv', 'contact_info.csv', 
        'personal_info.csv', 'location_info.csv', 'work_info.csv'
    ]
    
    removed_count = 0
    for filename in generated_files:
        file_path = os.path.join(csv_dir, filename)
        if os.path.exists(file_path):
            os.remove(file_path)
            print(f"Removed: {filename}")
            removed_count += 1
    
    if removed_count == 0:
        print("No generated files found to remove.")
    else:
        print(f"Total files removed: {removed_count}")


if __name__ == "__main__":
    main()
    
    # Ask user if they want to clean up
    cleanup_choice = input("\nClean up generated files from simple examples? (y/n): ")
    if cleanup_choice.lower() in ['y', 'yes']:
        cleanup_files()
