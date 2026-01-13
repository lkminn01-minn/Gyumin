import json
import sys

def validate_report(filepath):
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)

        if not isinstance(data, list):
            print("Error: Root element must be a list")
            sys.exit(1)

        for item in data:
            required_fields = [
                'title', 'description', 'deepLink', 'filePath',
                'lineNumber', 'confidence', 'rationale', 'context',
                'language', 'category', 'estimatedImpact'
            ]

            for field in required_fields:
                if field not in item:
                    print(f"Error: Missing field '{field}' in item: {item}")
                    sys.exit(1)

            if not isinstance(item['confidence'], int) or not (1 <= item['confidence'] <= 3):
                print(f"Error: Invalid confidence score: {item.get('confidence')}")
                sys.exit(1)

            valid_categories = [
                'n+1-query', 'caching', 'async-io', 'loop-optimization',
                'data-structure', 'other'
            ]
            if item['category'] not in valid_categories:
                print(f"Error: Invalid category: {item.get('category')}")
                sys.exit(1)

            if not isinstance(item['estimatedImpact'], int) or not (1 <= item['estimatedImpact'] <= 3):
                print(f"Error: Invalid estimatedImpact score: {item.get('estimatedImpact')}")
                sys.exit(1)

        print("Validation successful!")

    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON format: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    validate_report('performance_report.json')
