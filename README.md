# Merge CSV Files
=====================

**Project Title:** `merge_csv`
**Brief Description:** A Python utility to combine multiple CSV files into one.

## Features

* Merges multiple CSV files into a single file.
* Supports merging files based on header columns or row-based merging.
* Handles missing data and duplicate records.
* Customizable output file name and format.

## Installation
```bash
pip install -r requirements.txt
```

## Usage Examples
```python
import merge_csv

# Merge two CSV files
merge_csv.merge('file1.csv', 'file2.csv', 'output.csv')

# Merge three CSV files with row-based merging
merge_csv.merge(['file1.csv', 'file2.csv', 'file3.csv'], output_file='output.csv', mode='row')
```

## Usage Instructions

1. Run `merge_csv.merge()` or `merge_csv.merge()` with the required arguments.
2. Specify the input CSV files and the output file name (optional).
3. Choose between header-based or row-based merging modes.

## Requirements
* Python 3.8+
* pandas library (`pip install pandas`)

## License
This project is licensed under the MIT License. See LICENSE for details.