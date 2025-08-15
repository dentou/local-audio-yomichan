import argparse
import json
import sys

def filter_by_kanji(entries, query):
    """
    Filter dictionary entries whose any kanji field contains the query string.
    """
    results = []
    for entry in entries:
        kanji_list = entry.get("kanji", [])
        if any(query in k for k in kanji_list):
            results.append(entry)
    return results

def main():
    parser = argparse.ArgumentParser(
        description="Filter entries by kanji match from a JSON dictionary file."
    )
    parser.add_argument(
        "--input", "-i", required=True, help="Input JSON file"
    )
    parser.add_argument(
        "--output", "-o", required=True, help="Output JSON file"
    )
    parser.add_argument(
        "--kanji", "-k", required=True, help="Kanji string to match"
    )
    args = parser.parse_args()

    # Read input JSON
    try:
        with open(args.input, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error reading input: {e}")
        sys.exit(1)

    # Filter
    filtered = filter_by_kanji(data, args.kanji)

    # Write output JSON
    try:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(filtered, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error writing output: {e}")
        sys.exit(1)

    print(f"Found {len(filtered)} entries containing '{args.kanji}' in kanji.")

if __name__ == "__main__":
    main()
