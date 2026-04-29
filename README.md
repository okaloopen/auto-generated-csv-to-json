# Auto Generated CSV to JSON Converter

This repository contains a Python script that converts CSV files into JSON format. It reads a CSV file and outputs a JSON file with records represented as dictionaries.

## Features

- Reads standard comma-separated CSV files.
- Converts each row into a JSON object with keys from the header row.
- Supports specifying input and output file paths via command-line arguments.
- Uses only Python's built-in modules (no external dependencies).

## Installation

No special installation is required. Clone this repository or download the `main.py` script.

```
git clone https://github.com/okaloopen/auto-generated-csv-to-json.git
```

## Usage

Run the script with Python 3, specifying the input CSV file and the desired output JSON file:

```
python3 main.py -i input.csv -o output.json
```

Replace `input.csv` with the path to your CSV file and `output.json` with the desired JSON output path.

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests to improve the script.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
