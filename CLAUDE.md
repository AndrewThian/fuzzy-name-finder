# Product Requirements Document (PRD): Fuzzy Searcher for Approximate Name Matching

## Overview

### Goal
Develop a fuzzy search component that takes a sentence as input and identifies matches with a provided list of names, allowing for approximate (non-exact) matches. This tool will help users find relevant names even when there are typos, alternate spellings, or partial matches in the input sentence.

## Functional Requirements

### 1. Input/Output

**Input:**
- A single sentence (string)
- A list of names (array of strings), now loadable via an external JSON file

**Output:**
- A ranked list of matched names (array of objects), each with:
  - The matched name
  - A similarity/confidence score (0–1 or 0–100)
  - The matching substring(s) in the sentence

### 2. Matching Capabilities

**Fuzzy Matching:**
Should identify names in the sentence even if:
- There are typos (e.g., "Jonh" for "John")
- The name is a substring or part of a longer phrase
- There are extra or missing characters
- There are alternate spellings or phonetic similarities

**Case Insensitivity:**
Matches should not be affected by case differences.

**Multiple Matches:**
Should support finding multiple names in a single sentence.

### 3. Configurability

**Threshold:**
Allow configuration of the minimum similarity score required for a match.

**Algorithm Selection:**
Allow switching between different fuzzy matching algorithms (e.g., Levenshtein, Jaro-Winkler, token set ratio).

**Names Input Source:**
Accept the list of names as:
- A JSON file containing an array of names (e.g., `["John Smith", "Jane Doe", "Johnny Smyth"]`)
- (Optional) Inline comma-separated CLI string (for convenience/small sets)

## Non-Functional Requirements

### Performance
Must handle sentences of up to 500 characters and name lists of up to 10,000 entries with a response time under 500ms.

### Scalability
Should be easily extensible to support larger name lists or batch sentence processing.

### Language Support
Initial implementation should support English. Design should allow for future language expansion.

### Security
Input should be sanitized to prevent injection attacks or processing errors.

## Technical Details

### 1. Algorithm

**Tokenization and Normalization:**
- Lowercase all input
- Strip extra whitespace, standardize punctuation, and (optionally) remove diacritics
- Split into tokens (words)
- For multi-word names, preserve sequence for proper sliding window matching
- Generate n-gram windows from the sentence matching the token count of each name for substring alignment

**Similarity Computation:**
For every name, compare against all candidate substrings in the sentence (generated via sliding window), using:
- Levenshtein distance
- Jaro-Winkler similarity
- Token set/sort ratio, etc.
- Normalize and rank by score

Only include matches above user-configurable threshold.

### 2. API/CLI Design

#### CLI Parameters

| Parameter | Description |
|-----------|-------------|
| `--sentence` / `-s` | Input sentence |
| `--names-file` / `-f` | Path to JSON file containing array of names |
| `--threshold` / `-t` | Similarity threshold (default 75 or as configured) |
| `--algorithm` / `-a` | (Optional) Similarity algorithm to use |

#### Sample JSON Names File

```json
[
  "John Smith",
  "Jane Doe",
  "Johnny Smyth"
]
```

#### Example CLI Usage

```bash
python fuzzy_cli.py --sentence "I met Jonh Smth yesterday." --names-file names.json --threshold 70
```

**Output:** Prints a ranked list of matches with scores and matched substrings.

### 3. Error Handling

Return clear error for:
- Invalid/missing JSON file
- Malformed arrays
- Empty sentence or name list

Handle unexpected exceptions gracefully.

### 4. Logging & Monitoring

- Log each search and response time
- Track errors, invalid inputs, and performance

## Acceptance Criteria

- Loads name list via JSON file
- Returns relevant approximate matches for misspelled names in a sentence
- Supports configuration of similarity threshold and algorithm
- Supports up to 10,000 names with sub-500ms latency
- Provides clear error messages for invalid input and missing file
- Passes unit and integration tests for edge cases

## Future Enhancements

- Load names from additional formats (CSV, database)
- Batch processing of multiple sentences
- Add an option for inline name lists for very small or ad-hoc usage
- UI for interactive matching

## Out of Scope

- Real-time streaming search
- Named entity recognition beyond fuzzy matching
- Persistent storage of results

---

This revision formally documents loading name lists via JSON — ensuring an easily automatable, standard, and extensible workflow for your fuzzy search tool.