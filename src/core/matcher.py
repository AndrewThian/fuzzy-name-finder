from typing import List, Dict, Any, Tuple
from rapidfuzz import fuzz, process
import re


class FuzzyMatcher:
    """Core fuzzy matching engine for finding names in text."""
    
    def __init__(self, algorithm: str = 'levenshtein', threshold: int = 75):
        self.algorithm = algorithm
        self.threshold = threshold
        self._setup_scorer()
    
    def _setup_scorer(self):
        """Setup the scoring function based on selected algorithm."""
        algorithm_map = {
            'levenshtein': fuzz.ratio,
            'jaro_winkler': fuzz.WRatio,
            'token_set_ratio': fuzz.token_set_ratio
        }
        self.scorer = algorithm_map.get(self.algorithm, fuzz.ratio)
    
    def find_matches(self, sentence: str, names: List[str]) -> List[Dict[str, Any]]:
        """Find all matching names in the sentence."""
        sentence_lower = sentence.lower()
        results = []
        
        for name in names:
            name_lower = name.lower()
            tokens = name_lower.split()
            token_count = len(tokens)
            
            best_match = self._find_best_substring_match(sentence_lower, name_lower, token_count)
            
            if best_match and best_match['score'] >= self.threshold:
                best_match['name'] = name
                results.append(best_match)
        
        results.sort(key=lambda x: x['score'], reverse=True)
        return results
    
    def _find_best_substring_match(self, sentence: str, name: str, token_count: int) -> Dict[str, Any]:
        """Find the best matching substring in the sentence for a given name."""
        words = sentence.split()
        best_match = None
        best_score = 0
        
        if token_count == 1:
            for i, word in enumerate(words):
                score = self.scorer(word, name)
                if score > best_score:
                    best_score = score
                    best_match = {
                        'substring': word,
                        'score': score,
                        'position': self._get_word_position(sentence, word, i)
                    }
        else:
            for i in range(len(words) - token_count + 1):
                substring = ' '.join(words[i:i + token_count])
                score = self.scorer(substring, name)
                if score > best_score:
                    best_score = score
                    best_match = {
                        'substring': substring,
                        'score': score,
                        'position': self._get_substring_position(sentence, substring, i)
                    }
        
        if best_score < 50:
            fuzzy_matches = self._fuzzy_search_in_sentence(sentence, name)
            if fuzzy_matches:
                best_fuzzy = max(fuzzy_matches, key=lambda x: x[1])
                if best_fuzzy[1] > best_score:
                    best_match = {
                        'substring': best_fuzzy[0],
                        'score': best_fuzzy[1],
                        'position': sentence.find(best_fuzzy[0])
                    }
        
        return best_match
    
    def _fuzzy_search_in_sentence(self, sentence: str, name: str) -> List[Tuple[str, float]]:
        """Perform fuzzy search across the entire sentence."""
        name_len = len(name)
        matches = []
        
        for i in range(len(sentence) - name_len + 1):
            substring = sentence[i:i + name_len]
            score = self.scorer(substring, name)
            if score >= self.threshold:
                matches.append((substring, score))
        
        for offset in [-2, -1, 1, 2]:
            adj_len = name_len + offset
            if adj_len < 1 or adj_len > len(sentence):
                continue
            
            for i in range(len(sentence) - adj_len + 1):
                substring = sentence[i:i + adj_len]
                score = self.scorer(substring, name)
                if score >= self.threshold:
                    matches.append((substring, score))
        
        return matches
    
    def _get_word_position(self, sentence: str, word: str, word_index: int) -> int:
        """Get the character position of a word in the sentence."""
        words = sentence.split()
        position = 0
        for i in range(word_index):
            position += len(words[i]) + 1
        return position
    
    def _get_substring_position(self, sentence: str, substring: str, start_word_index: int) -> int:
        """Get the character position of a substring in the sentence."""
        words = sentence.split()
        position = 0
        for i in range(start_word_index):
            position += len(words[i]) + 1
        return position