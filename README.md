# Fuzzy Name Finder

A command-line tool for finding names in sentences with fuzzy matching support. This tool can identify names even with typos, alternate spellings, or partial matches.

## Features

- **Fuzzy Matching**: Finds names despite typos or variations
- **Multiple Algorithms**: Supports Levenshtein, Jaro-Winkler, and token set ratio
- **Configurable Threshold**: Adjust sensitivity of matching
- **JSON Input**: Load names from JSON files
- **Detailed Output**: Shows match scores, positions, and context

## Installation

1. Clone or download this repository

2. Create and activate a virtual environment (recommended):

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

3. Install the required dependencies:
```bash
pip install -r requirements.txt
```

**Note:** To deactivate the virtual environment when you're done, simply run:
```bash
deactivate
```

## Usage

### Basic Command Structure

```bash
python fuzzy_cli.py --sentence "YOUR_SENTENCE" --names-file "PATH_TO_NAMES.json"
```

### Command-Line Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--sentence` | `-s` | Input sentence to search for names | Required |
| `--names-file` | `-f` | Path to JSON file containing names | Required |
| `--threshold` | `-t` | Similarity threshold (0-100) | 75 |
| `--algorithm` | `-a` | Matching algorithm: `levenshtein`, `jaro_winkler`, or `token_set_ratio` | levenshtein |

### Examples

#### Example 1: Basic Usage

First, create a names file `names.json`:
```json
[
  "John Smith",
  "Jane Doe",
  "Robert Johnson",
  "Maria Garcia"
]
```

Run the fuzzy finder:
```bash
python fuzzy_cli.py --sentence "I met Jon Smth at the conference yesterday" --names-file names.json
```

Output:
```
Found 1 match:

1. Name: John Smith
   Score: 85.0%
   Matched substring: "Jon Smth"
   Position in sentence: 6
   Context: ...I met [Jon Smth] at the conference...
```

#### Example 2: Multiple Matches with Lower Threshold

```bash
python fuzzy_cli.py --sentence "Jane Do and Roberto Jonson were there" --names-file names.json --threshold 70
```

Output:
```
Found 2 matches:

1. Name: Jane Doe
   Score: 87.5%
   Matched substring: "Jane Do"
   Position in sentence: 0
   Context: ...[Jane Do] and Roberto Jonso...

2. Name: Robert Johnson
   Score: 76.9%
   Matched substring: "Roberto Jonson"
   Position in sentence: 12
   Context: ...ane Do and [Roberto Jonson] were there...
```

#### Example 3: Using Different Algorithm

```bash
python fuzzy_cli.py --sentence "Mari Gracia called me" --names-file names.json --algorithm jaro_winkler
```

#### Example 4: No Matches (Threshold Too High)

```bash
python fuzzy_cli.py --sentence "Bob and Alice went home" --names-file names.json --threshold 90
```

Output:
```
No matches found.
```

### Creating a Names JSON File

The names file should be a JSON array of strings:

```json
[
  "John Smith",
  "Jane Doe",
  "Johnny Smyth",
  "María García",
  "Jean-Pierre Dupont",
  "李明 (Li Ming)",
  "José María Rodriguez"
]
```

### Tips for Best Results

1. **Adjust Threshold**: Lower threshold (60-70) for more matches but potentially more false positives. Higher threshold (80-90) for stricter matching.

2. **Algorithm Selection**:
   - `levenshtein`: Best for simple character differences
   - `jaro_winkler`: Better for typos at the beginning of names
   - `token_set_ratio`: Good for reordered words (e.g., "Smith John" vs "John Smith")

3. **Name Format**: Include common variations of names in your JSON file for better matching.

## Error Handling

The tool provides clear error messages for common issues:

- Missing or invalid JSON file
- Empty sentence or name list
- Malformed JSON structure
- Invalid threshold values

## Performance

- Handles sentences up to 500 characters
- Supports name lists up to 10,000 entries
- Response time under 500ms for typical usage