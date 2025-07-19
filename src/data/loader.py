import json
from typing import List
from pathlib import Path
from ..utils.exceptions import FuzzyFinderError


def load_names_from_json(file_path: str) -> List[str]:
    """Load names from a JSON file.
    
    Args:
        file_path: Path to JSON file containing array of names
        
    Returns:
        List of names loaded from the file
        
    Raises:
        FuzzyFinderError: If file cannot be read or parsed
    """
    try:
        path = Path(file_path)
        
        if not path.exists():
            raise FuzzyFinderError(f"File not found: {file_path}")
        
        if not path.is_file():
            raise FuzzyFinderError(f"Path is not a file: {file_path}")
        
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        if not isinstance(data, list):
            raise FuzzyFinderError("JSON file must contain an array of names")
        
        names = []
        for item in data:
            if not isinstance(item, str):
                raise FuzzyFinderError("All items in the array must be strings")
            
            cleaned_name = item.strip()
            if cleaned_name:
                names.append(cleaned_name)
        
        if not names:
            raise FuzzyFinderError("No valid names found in the file")
        
        return names
        
    except json.JSONDecodeError as e:
        raise FuzzyFinderError(f"Invalid JSON format: {e}")
    except UnicodeDecodeError as e:
        raise FuzzyFinderError(f"File encoding error: {e}")
    except Exception as e:
        if isinstance(e, FuzzyFinderError):
            raise
        raise FuzzyFinderError(f"Error reading file: {e}")