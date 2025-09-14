# Quick Start Guide

## Installation
```bash
pip install pandas
```

## 1. GUI Mode
```bash
python csv_column_selector_gui.py
```

## 2. Command Line Mode

### Show available columns:
```bash
python csv_processor.py -i csv_files/your_file.csv --show-columns
```

### Show file information:
```bash
python csv_processor.py -i csv_files/your_file.csv --info
```

### Preview data:
```bash
python csv_processor.py -i csv_files/your_file.csv --preview 20
```

### Get column statistics:
```bash
python csv_processor.py -i csv_files/your_file.csv --stats column_name
```

### Filter CSV:
```bash
python csv_processor.py -i csv_files/input.csv -c "column1,column2" -o csv_files/output.csv
```

## 3. Python Module

```python
from csv_processor import CSVProcessor

# Initialize
processor = CSVProcessor('csv_files/input.csv')

# Get columns
columns = processor.get_columns()

# Get file info
info = processor.get_file_info()

# Preview data
preview = processor.preview_data(nrows=10)

# Get column stats
stats = processor.get_column_stats('column_name')

# Filter data
result = processor.filter_columns(['col1', 'col2'], 'csv_files/output.csv')
```

## Examples

### Basic filtering:
```bash
python csv_processor.py -i csv_files/example.csv -c "name,age" -o csv_files/filtered.csv
```

### Multiple columns:
```bash
python csv_processor.py -i csv_files/data.csv -c "id,name,email,phone" -o csv_files/contacts.csv
```

### In Python script:
```python
from csv_processor import CSVProcessor

processor = CSVProcessor('csv_files/employees.csv')
processor.filter_columns(['name', 'salary', 'department'], 'csv_files/payroll.csv')
```
