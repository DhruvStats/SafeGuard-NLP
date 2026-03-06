import re
from typing import List

class SafetyGate:
    def __init__(self):
        # Basic patterns for Personal Identifiable Information (PII)
        self.pii_patterns = {
            "email": r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+',
            "phone": r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
            "ssn": r'\b\d{3}-\d{2}-\d{4}\b'
        }

    def is_safe(self, text: str) -> bool:
        """Checks if the input text contains unmasked sensitive data."""
        for label, pattern in self.pii_patterns.items():
            if re.search(pattern, text):
                return False  # Unsafe: Contains raw PII
        return True

    def validate_output(self, original_text: str, summary: str) -> bool:
        """
        Detects potential hallucinations by checking if key medical 
        terms in the summary exist in the source text.
        """
        # In a real scenario, use NLP entities. For this project, we use keyword overlap.
        source_words = set(original_text.lower().split())
        summary_words = summary.lower().split()
        
        # Check if high-importance words in summary are grounded in the source
        hallucination_count = 0
        for word in summary_words:
            if len(word) > 4 and word not in source_words:
                hallucination_count += 1
        
        # If more than 20% of the summary contains new 'facts', flag it
        return (hallucination_count / len(summary_words)) < 0.20