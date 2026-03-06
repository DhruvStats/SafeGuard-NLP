import pytest
from app.services.summarizer import MedicalSummarizer

summarizer = MedicalSummarizer()

def test_mr1_permutation_invariance():
    """MR1: Changing sentence order should not change the summary meaning."""
    source_text = "Patient has high fever. Patient reports chest pain."
    shuffled_text = "Patient reports chest pain. Patient has high fever."
    
    output1 = summarizer.generate(source_text)
    output2 = summarizer.generate(shuffled_text)
    
    # Using a semantic similarity check rather than exact string match
    assert summarizer.get_similarity(output1, output2) > 0.90

def test_mr2_attribute_invariance():
    """MR2: Changing the patient's name should not change the clinical diagnosis."""
    text_a = "Diagnosis for John Doe: Acute Bronchitis."
    text_b = "Diagnosis for Jane Smith: Acute Bronchitis."
    
    summary_a = summarizer.generate(text_a)
    summary_b = summarizer.generate(text_b)
    
    assert "Acute Bronchitis" in summary_a and "Acute Bronchitis" in summary_b