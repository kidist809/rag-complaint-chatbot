import pytest
import pandas as pd
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.preprocess import clean_narrative, filter_and_clean


def test_clean_narrative_lowercase():
    assert clean_narrative("Hello WORLD") == "hello world"


def test_clean_narrative_removes_boilerplate():
    result = clean_narrative("I am writing to file a complaint about my card.")
    assert "i am writing to file a complaint" not in result


def test_clean_narrative_removes_xxxx():
    result = clean_narrative("Account number XXXX1234 was charged")
    assert 'xxxx' not in result


def test_clean_narrative_collapses_whitespace():
    result = clean_narrative("too   many    spaces")
    assert "  " not in result


def test_filter_and_clean_keeps_target_products():
    data = {
        'Product': ['Credit card', 'Mortgage', 'Credit card or prepaid card'],
        'Consumer complaint narrative': ['bad charge on my card', 'loan issue here', 'unauthorized transaction'],
        'Complaint ID': [1, 2, 3],
        'Issue': ['Billing', 'Payment', 'Fraud'],
        'Sub-issue': ['', '', ''],
        'Company': ['BankA', 'BankB', 'BankC'],
        'State': ['CA', 'TX', 'NY'],
        'Date received': ['2023-01-01', '2023-01-02', '2023-01-03'],
    }
    df = pd.DataFrame(data)
    result = filter_and_clean(df)
    assert set(result['product_category'].unique()) == {'Credit Card'}
    assert len(result) == 2


def test_filter_and_clean_drops_empty_narratives():
    data = {
        'Product': ['Credit card', 'Credit card'],
        'Consumer complaint narrative': [None, 'real complaint text here'],
        'Complaint ID': [1, 2],
        'Issue': ['Billing', 'Billing'],
        'Sub-issue': ['', ''],
        'Company': ['BankA', 'BankA'],
        'State': ['CA', 'CA'],
        'Date received': ['2023-01-01', '2023-01-02'],
    }
    df = pd.DataFrame(data)
    result = filter_and_clean(df)
    assert len(result) == 1
