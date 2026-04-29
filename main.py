import csv
import json
import argparse


def csv_to_json(input_path: str, output_path: str) -> None:
    """Convert a CSV file to JSON.

    Args:
        input_path: Path to the input CSV file.
        output_path: Path where the JSON output will be written.
    """
    with open(input_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        data = list(reader)

    with open(output_path, 'w', encoding='utf-8') as jsonfile:
        json.dump(data, jsonfile, indent=4, ensure_ascii=False)

    print(f"Converted '{input_path}' to '{output_path}'.")


def main() -> None:
    """Parse command-line arguments and perform the CSV to JSON conversion."""
    parser = argparse.ArgumentParser(description="Convert a CSV file to JSON format.")
    parser.add_argument('-i', '--input', required=True, help='Path to the input CSV file.')
    parser.add_argument('-o', '--output', required=True, help='Path to the output JSON file.')
    args = parser.parse_args()

    csv_to_json(args.input, args.output)


if __name__ == "__main__":
    main()
