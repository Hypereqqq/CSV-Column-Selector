# CSV Column Selector

A versatile program for selecting columns from large CSV files with multiple interfaces: graphical user interface, command line, and programmatic API.

## Features

- **Multiple Interfaces**: GUI, command line, and programmatic API
- **Modular Design**: Separated GUI and core functionality for better maintainability
- Handles very large CSV files (even 4+ million rows)
- Graphical interface for column selection using checkboxes
- Command line interface for automation and scripting
- Python API for integration into other programs
- Preview of first 1000 rows of data
- Automatic column width adjustment based on content
- Custom file name and location selection for output
- Automatic creation of filtered CSV file with selected columns
- Safe error handling (try-catch blocks throughout)
- Multi-threaded processing for better responsiveness
- Detailed file information (size, row count, column count)
- Column statistics and analysis capabilities

## Requirements

- Python 3.7+
- pandas
- tkinter (usually included with Python by default)

## Installation

```bash
pip install -r requirements.txt
```

## Project Structure

```
CSV_Column_Selector/
├── csv_processor.py              # Core functionality and CLI
├── csv_column_selector_gui.py    # GUI interface
├── module_simple_examples.py     # Simple usage examples
├── module_advanced_examples.py   # Advanced usage examples
├── requirements.txt              # Dependencies
├── README.md                     # This file
├── QUICKSTART.md                # Quick start guide
└── csv_files/                   # Directory for CSV files
    ├── example.csv              # Sample data file
    └── [generated files]        # Output files from examples
```

## Usage

### 1. Graphical User Interface (GUI)

Run the GUI application:

```bash
python csv_column_selector_gui.py
```

Steps:
1. Click "Select CSV File" and choose your file
2. The program will show columns and preview of the first 1000 rows
3. Select columns you want to keep using checkboxes
4. Use "Select All" or "Deselect All" buttons for convenience
5. Click "Save Selected Columns"
6. Choose the location and name for your output file
7. The program will create a new CSV file with only the selected columns

### 2. Command Line Interface

#### Show available columns:
```bash
python csv_processor.py -i csv_files/example.csv --show-columns
```

#### Show file information:
```bash
python csv_processor.py -i csv_files/example.csv --info
```

#### Preview data:
```bash
python csv_processor.py -i csv_files/example.csv --preview 20
```

#### Get column statistics:
```bash
python csv_processor.py -i csv_files/example.csv --stats column_name
```

#### Filter CSV file:
```bash
python csv_processor.py -i csv_files/input.csv -c "column1,column2,column3" -o csv_files/output.csv
```

#### Examples:
```bash
# Filter employee data to include only name and salary
python csv_processor.py -i csv_files/employees.csv -c "name,surname,salary" -o csv_files/payroll.csv

# Extract specific columns from large dataset
python csv_processor.py -i csv_files/data.csv -c "id,timestamp,value" -o csv_files/filtered_data.csv

# Show all available columns first
python csv_processor.py -i csv_files/data.csv --show-columns

# Get file information
python csv_processor.py -i csv_files/data.csv --info

# Preview first 50 rows
python csv_processor.py -i csv_files/data.csv --preview 50

# Get statistics for age column
python csv_processor.py -i csv_files/data.csv --stats age
```

#### Command Line Arguments:
- `-i, --input`: Input CSV file path (required)
- `-c, --columns`: Comma-separated list of column names to keep
- `-o, --output`: Output CSV file path
- `--show-columns`: Show available columns and exit
- `--info`: Show file information and exit
- `--preview N`: Preview first N rows (default: 10)
- `--stats COLUMN`: Show statistics for a specific column

### 3. Programmatic API

Use as a Python module in your code:

```python
from csv_processor import CSVProcessor

# Initialize processor
processor = CSVProcessor('csv_files/input.csv')

# Get available columns
columns = processor.get_columns()
print("Available columns:", columns)

# Get file information
info = processor.get_file_info()
print(f"File size: {info['size_mb']:.2f} MB")
print(f"Estimated rows: {info['estimated_rows']:,}")

# Preview data
preview = processor.preview_data(nrows=10)
print(preview)

# Get column statistics
stats = processor.get_column_stats('age')
print(f"Mean age: {stats.get('mean', 'N/A')}")

# Filter and save specific columns
result = processor.filter_columns(
    selected_columns=['name', 'age', 'city'],
    output_file='csv_files/filtered_output.csv'
)

print(f"Processed {result['rows']} rows")
print(f"Output file size: {result['output_size_mb']:.2f} MB")
```

#### API Methods:

**CSVProcessor(input_file)**
- `input_file`: Path to input CSV file

**get_columns()**
- Returns: List of column names

**get_file_info()**
- Returns: Dictionary with file information (size, columns, estimated rows)

**preview_data(nrows=10, columns=None)**
- `nrows`: Number of rows to preview
- `columns`: Specific columns to preview (optional)
- Returns: pandas DataFrame

**get_column_stats(column_name, sample_size=1000)**
- `column_name`: Name of the column to analyze
- `sample_size`: Number of rows to sample for statistics
- Returns: Dictionary with column statistics

**load_csv(nrows=None)**
- `nrows`: Number of rows to load (optional)
- Returns: pandas DataFrame

**filter_columns(selected_columns, output_file, show_progress=True)**
- `selected_columns`: List of column names to keep
- `output_file`: Path for output file
- `show_progress`: Whether to show progress information
- Returns: Dictionary with operation details

# Filter and save specific columns
result = processor.filter_columns(
    selected_columns=['name', 'age', 'city'],
    output_file='filtered_output.csv'
)

print(f"Processed {result['rows']} rows")
print(f"Output file size: {result['output_size_mb']:.2f} MB")
```

#### API Methods:

**CSVProcessor(input_file)**
- `input_file`: Path to input CSV file

**get_columns()**
- Returns: List of column names

**load_csv(nrows=None)**
- `nrows`: Number of rows to load (optional)
- Returns: pandas DataFrame

**filter_columns(selected_columns, output_file, show_progress=True)**
- `selected_columns`: List of column names to keep
- `output_file`: Path for output file
- `show_progress`: Whether to show progress information
- Returns: Dictionary with operation details

## Example Data

For file `csv_files/example.csv`:
```
name,surname,number,age,city,profession
Jan,Kowalski,123,25,Warsaw,Developer
Marta,Kasprzak,1245,30,Kraków,Designer
...
```

### GUI Example:
After selecting `name` and `surname` columns, a new file will be created:
```
name,surname
Jan,Kowalski
Marta,Kasprzak
...
```

### Command Line Example:
```bash
python csv_processor.py -i csv_files/example.csv -c "name,age" -o csv_files/young_people.csv
```

### API Example:
```python
processor = CSVProcessor('csv_files/example.csv')
result = processor.filter_columns(['name', 'profession'], 'csv_files/professionals.csv')
```

## Optimizations for Large Files

- Files > 100MB: program loads only a sample for preview but saves all data
- Uses pandas.read_csv with `usecols` parameter for efficiency
- Multi-threaded processing prevents interface freezing
- Progress bar shows operation status
- Automatic column width adjustment for better readability

## Error Handling

The program handles:
- Invalid CSV files
- Corrupted data
- Missing columns
- Memory issues
- Read/write errors
- File access problems

All errors are displayed in user-friendly messages.

## Advanced Examples

### Batch Processing Script
```python
from csv_processor import CSVProcessor
import os

# Process multiple files
input_dir = 'csv_files'
output_dir = 'csv_files'

for filename in os.listdir(input_dir):
    if filename.endswith('.csv') and not filename.startswith('filtered_'):
        input_path = os.path.join(input_dir, filename)
        output_path = os.path.join(output_dir, f'filtered_{filename}')
        
        processor = CSVProcessor(input_path)
        processor.filter_columns(['id', 'name', 'value'], output_path)
```

### Integration with Data Pipeline
```python
from csv_processor import CSVProcessor

def process_customer_data(input_file, output_file):
    processor = CSVProcessor(f'csv_files/{input_file}')
    
    # Get only customer-related columns
    customer_columns = ['customer_id', 'name', 'email', 'phone']
    
    result = processor.filter_columns(customer_columns, f'csv_files/{output_file}')
    
    return {
        'success': True,
        'rows_processed': result['rows'],
        'output_size': result['output_size_mb']
    }
```

### Column Analysis Example
```python
from csv_processor import CSVProcessor

processor = CSVProcessor('csv_files/data.csv')

# Analyze all columns
columns = processor.get_columns()
for col in columns:
    stats = processor.get_column_stats(col)
    print(f"{col}: {stats['data_type']}, {stats['unique_count']} unique values")
```

## Examples Files

Run the provided example files to see the tool in action:

```bash
# Simple examples
python module_simple_examples.py

# Advanced examples
python module_advanced_examples.py
```

## License

This project is licensed under the MIT License - see the LICENSE.txt file for details.
