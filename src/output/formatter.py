from typing import List, Dict, Any
import json


def format_results(matches: List[Dict[str, Any]], sentence: str) -> str:
    """Format match results for display.
    
    Args:
        matches: List of match dictionaries with name, score, substring, position
        sentence: Original input sentence
        
    Returns:
        Formatted string output
    """
    if not matches:
        return "No matches found."
    
    output_lines = [
        f"Found {len(matches)} match{'es' if len(matches) > 1 else ''}:",
        ""
    ]
    
    for i, match in enumerate(matches, 1):
        output_lines.append(f"{i}. Name: {match['name']}")
        output_lines.append(f"   Score: {match['score']:.1f}%")
        output_lines.append(f"   Matched substring: \"{match['substring']}\"")
        output_lines.append(f"   Position in sentence: {match['position']}")
        
        context = _get_context(sentence, match['position'], len(match['substring']))
        output_lines.append(f"   Context: ...{context}...")
        output_lines.append("")
    
    return '\n'.join(output_lines)


def format_results_json(matches: List[Dict[str, Any]], sentence: str) -> str:
    """Format match results as JSON.
    
    Args:
        matches: List of match dictionaries
        sentence: Original input sentence
        
    Returns:
        JSON formatted string
    """
    output = {
        'sentence': sentence,
        'matches_count': len(matches),
        'matches': matches
    }
    return json.dumps(output, indent=2)


def _get_context(sentence: str, position: int, length: int, context_chars: int = 20) -> str:
    """Get surrounding context for a match.
    
    Args:
        sentence: Original sentence
        position: Starting position of match
        length: Length of matched substring
        context_chars: Number of characters to show before/after
        
    Returns:
        Context string with match highlighted
    """
    start = max(0, position - context_chars)
    end = min(len(sentence), position + length + context_chars)
    
    prefix = sentence[start:position]
    match = sentence[position:position + length]
    suffix = sentence[position + length:end]
    
    return f"{prefix}[{match}]{suffix}"