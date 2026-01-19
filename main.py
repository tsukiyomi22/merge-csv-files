import csv
import os

def merge_csv_files(file_paths: list[str]) -> None:
    """
    Merge multiple CSV files into one.

    Args:
        file_paths (list[str]): List of paths to the CSV files to be merged.
    """

    # Check if input is a list of strings
    if not isinstance(file_paths, list) or not all(isinstance(path, str) for path in file_paths):
        raise ValueError("Input must be a list of string file paths.")

    # Create output file name by taking the last part of the first file path
    output_file_name = os.path.splitext(os.path.basename(file_paths[0]))[0] + ".csv"

    try:
        with open(output_file_name, 'w', newline='') as output_file:
            writer = csv.writer(output_file)

            # Write header if it exists in any of the input files
            headers = set()
            for file_path in file_paths:
                with open(file_path, 'r') as input_file:
                    reader = csv.reader(input_file)
                    headers.update(next(reader) if reader else [])

            writer.writerow(headers)

            # Read and write each row from the input files
            for file_path in file_paths:
                with open(file_path, 'r') as input_file:
                    reader = csv.reader(input_file)
                    for row in reader:
                        writer.writerow(row)

        print(f"CSV files merged successfully into {output_file_name}.")

    except FileNotFoundError as e:
        print(f"Error: One or more CSV files not found. Error message: {e}")
    except Exception as e:
        print(f"An error occurred while merging CSV files. Error message: {e}")


if __name__ == "__main__":
    # Example usage
    file_paths = ["file1.csv", "file2.csv", "file3.csv"]
    merge_csv_files(file_paths)