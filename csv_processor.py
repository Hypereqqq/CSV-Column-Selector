import pandas as pd
import os
from pathlib import Path
import argparse
import sys


class CSVProcessor:
    """
    Class for programmatic CSV processing without GUI
    """
    
    def __init__(self, input_file):
        """
        Initialize CSV processor
        
        Args:
            input_file (str): Path to input CSV file
        """
        self.input_file = Path(input_file)
        if not self.input_file.exists():
            raise FileNotFoundError(f"Input file not found: {input_file}")
        
        self.df = None
        self.columns = None
    
    def load_csv(self, nrows=None):
        """
        Load CSV file
        
        Args:
            nrows (int, optional): Number of rows to load. If None, loads all rows.
        
        Returns:
            pandas.DataFrame: Loaded data
        """
        try:
            if nrows:
                self.df = pd.read_csv(self.input_file, nrows=nrows)
            else:
                self.df = pd.read_csv(self.input_file)
            
            self.columns = list(self.df.columns)
            return self.df
        
        except Exception as e:
            raise Exception(f"Error loading CSV file: {str(e)}")
    
    def get_columns(self):
        """
        Get list of available columns
        
        Returns:
            list: List of column names
        """
        if self.columns is None:
            # Load only first row to get column names
            sample_df = pd.read_csv(self.input_file, nrows=1)
            self.columns = list(sample_df.columns)
        
        return self.columns
    
    def get_file_info(self):
        """
        Get basic information about the CSV file
        
        Returns:
            dict: File information including size, columns count, estimated rows
        """
        try:
            # Get file size
            file_size = self.input_file.stat().st_size
            file_size_mb = file_size / (1024 * 1024)
            
            # Get columns
            columns = self.get_columns()
            
            # Estimate row count (quick estimation)
            with open(self.input_file, 'r', encoding='utf-8') as f:
                first_line = f.readline()
                line_length = len(first_line)
            
            estimated_rows = max(1, file_size // line_length - 1)  # -1 for header
            
            return {
                'file_path': str(self.input_file),
                'file_name': self.input_file.name,
                'size_bytes': file_size,
                'size_mb': file_size_mb,
                'columns': columns,
                'columns_count': len(columns),
                'estimated_rows': estimated_rows
            }
        
        except Exception as e:
            raise Exception(f"Error getting file info: {str(e)}")
    
    def preview_data(self, nrows=10, columns=None):
        """
        Get preview of the data
        
        Args:
            nrows (int): Number of rows to preview
            columns (list, optional): Specific columns to preview
        
        Returns:
            pandas.DataFrame: Preview data
        """
        try:
            if columns:
                preview_df = pd.read_csv(self.input_file, nrows=nrows, usecols=columns)
            else:
                preview_df = pd.read_csv(self.input_file, nrows=nrows)
            
            return preview_df
        
        except Exception as e:
            raise Exception(f"Error previewing data: {str(e)}")
    
    def filter_columns(self, selected_columns, output_file, show_progress=True):
        """
        Filter CSV to include only selected columns
        
        Args:
            selected_columns (list): List of column names to keep
            output_file (str): Path for output file
            show_progress (bool): Whether to show progress information
        
        Returns:
            dict: Information about the operation (input/output sizes, row/column counts)
        """
        try:
            output_path = Path(output_file)
            
            # Validate selected columns
            available_columns = self.get_columns()
            invalid_columns = [col for col in selected_columns if col not in available_columns]
            
            if invalid_columns:
                raise ValueError(f"Invalid column names: {invalid_columns}")
            
            if not selected_columns:
                raise ValueError("No columns selected")
            
            # Get input file size
            input_size = self.input_file.stat().st_size
            input_size_mb = input_size / (1024 * 1024)
            
            if show_progress:
                print(f"Processing file: {self.input_file.name}")
                print(f"Input file size: {input_size_mb:.2f} MB")
                print(f"Selected columns: {', '.join(selected_columns)}")
            
            # Load data with selected columns only
            df_filtered = pd.read_csv(self.input_file, usecols=selected_columns)
            
            # Save to output file
            df_filtered.to_csv(output_path, index=False)
            
            # Get output file size
            output_size = output_path.stat().st_size
            output_size_mb = output_size / (1024 * 1024)
            
            result_info = {
                'input_file': str(self.input_file),
                'output_file': str(output_path),
                'input_size_mb': input_size_mb,
                'output_size_mb': output_size_mb,
                'total_columns': len(available_columns),
                'selected_columns': len(selected_columns),
                'selected_column_names': selected_columns,
                'rows': len(df_filtered)
            }
            
            if show_progress:
                print(f"Output file: {output_path.name}")
                print(f"Output file size: {output_size_mb:.2f} MB")
                print(f"Rows processed: {len(df_filtered):,}")
                print(f"Columns: {len(selected_columns)} of {len(available_columns)}")
                print("Operation completed successfully!")
            
            return result_info
            
        except Exception as e:
            raise Exception(f"Error filtering CSV: {str(e)}")
    
    def get_column_stats(self, column_name, sample_size=1000):
        """
        Get basic statistics for a specific column
        
        Args:
            column_name (str): Name of the column
            sample_size (int): Number of rows to sample for statistics
        
        Returns:
            dict: Column statistics
        """
        try:
            if column_name not in self.get_columns():
                raise ValueError(f"Column '{column_name}' not found")
            
            # Load sample data
            sample_df = pd.read_csv(self.input_file, nrows=sample_size, usecols=[column_name])
            column_data = sample_df[column_name]
            
            stats = {
                'column_name': column_name,
                'sample_size': len(column_data),
                'non_null_count': column_data.count(),
                'null_count': column_data.isna().sum(),
                'unique_count': column_data.nunique(),
                'data_type': str(column_data.dtype)
            }
            
            # Add numeric statistics if applicable
            if pd.api.types.is_numeric_dtype(column_data):
                stats.update({
                    'mean': column_data.mean(),
                    'std': column_data.std(),
                    'min': column_data.min(),
                    'max': column_data.max(),
                    'median': column_data.median()
                })
            
            # Add sample values
            stats['sample_values'] = column_data.dropna().head(5).tolist()
            
            return stats
        
        except Exception as e:
            raise Exception(f"Error getting column statistics: {str(e)}")


def command_line_interface():
    """Handle command line interface"""
    parser = argparse.ArgumentParser(
        description="CSV Column Selector - Filter CSV files by selecting specific columns",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Filter CSV to include only name and age columns
  python csv_processor.py -i data.csv -c name,age -o filtered_data.csv
  
  # Show available columns in a CSV file
  python csv_processor.py -i data.csv --show-columns
  
  # Show file information
  python csv_processor.py -i data.csv --info
  
  # Preview data
  python csv_processor.py -i data.csv --preview
  
  # Get column statistics
  python csv_processor.py -i data.csv --stats column_name
        """
    )
    
    parser.add_argument('-i', '--input', required=True, 
                       help='Input CSV file path')
    parser.add_argument('-c', '--columns', 
                       help='Comma-separated list of column names to keep (e.g., "name,age,city")')
    parser.add_argument('-o', '--output', 
                       help='Output CSV file path')
    parser.add_argument('--show-columns', action='store_true',
                       help='Show available columns in the input file and exit')
    parser.add_argument('--info', action='store_true',
                       help='Show file information and exit')
    parser.add_argument('--preview', type=int, nargs='?', const=10,
                       help='Preview first N rows (default: 10)')
    parser.add_argument('--stats', 
                       help='Show statistics for a specific column')
    
    args = parser.parse_args()
    
    try:
        # Initialize processor
        processor = CSVProcessor(args.input)
        
        # Show file info if requested
        if args.info:
            info = processor.get_file_info()
            print(f"\nFile Information for '{info['file_name']}':")
            print("-" * 50)
            print(f"Size: {info['size_mb']:.2f} MB")
            print(f"Columns: {info['columns_count']}")
            print(f"Estimated rows: {info['estimated_rows']:,}")
            return
        
        # Show columns if requested
        if args.show_columns:
            columns = processor.get_columns()
            print(f"\nAvailable columns in '{args.input}':")
            print("-" * 50)
            for i, col in enumerate(columns, 1):
                print(f"{i:3d}. {col}")
            print(f"\nTotal columns: {len(columns)}")
            return
        
        # Show preview if requested
        if args.preview is not None:
            preview_df = processor.preview_data(nrows=args.preview)
            print(f"\nData preview (first {args.preview} rows):")
            print("-" * 50)
            print(preview_df.to_string())
            return
        
        # Show column statistics if requested
        if args.stats:
            stats = processor.get_column_stats(args.stats)
            print(f"\nColumn Statistics for '{args.stats}':")
            print("-" * 50)
            print(f"Data type: {stats['data_type']}")
            print(f"Non-null values: {stats['non_null_count']:,}")
            print(f"Null values: {stats['null_count']:,}")
            print(f"Unique values: {stats['unique_count']:,}")
            
            if 'mean' in stats:
                print(f"Mean: {stats['mean']:.2f}")
                print(f"Std: {stats['std']:.2f}")
                print(f"Min: {stats['min']}")
                print(f"Max: {stats['max']}")
                print(f"Median: {stats['median']}")
            
            print(f"Sample values: {stats['sample_values']}")
            return
        
        # Check if columns and output are provided for filtering
        if not args.columns or not args.output:
            print("Error: Both --columns and --output are required for filtering.")
            print("Use --show-columns to see available columns first.")
            print("Use --info to see file information.")
            parser.print_help()
            return
        
        # Parse column names
        selected_columns = [col.strip() for col in args.columns.split(',')]
        
        # Filter CSV
        result = processor.filter_columns(selected_columns, args.output)
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


def main():
    """Main function for command line usage"""
    command_line_interface()


if __name__ == "__main__":
    main()
