import re
import pandas as pd

PRODUCT_MAP = {
    'Credit card': 'Credit Card',
    'Credit card or prepaid card': 'Credit Card',
    'Consumer Loan': 'Personal Loan',
    'Personal loan': 'Personal Loan',
    'Payday loan, title loan, or personal loan': 'Personal Loan',
    'Bank account or service': 'Savings Account',
    'Checking or savings account': 'Savings Account',
    'Money transfer, virtual currency, or service': 'Money Transfer',
    'Money transfers': 'Money Transfer',
}

BOILERPLATE_PATTERNS = [
    r'i am writing to (file|submit|make) a complaint.*?\.',
    r'xxxx+',
    r'xx/xx/xxxx',
]


def clean_narrative(text: str) -> str:
    text = text.lower()
    for pattern in BOILERPLATE_PATTERNS:
        text = re.sub(pattern, ' ', text, flags=re.IGNORECASE)
    text = re.sub(r'[^a-z0-9\s.,!?\'\-]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def filter_and_clean(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    narrative_col = 'consumer_complaint_narrative'

    df['product_category'] = df['product'].map(PRODUCT_MAP)
    df = df[df['product_category'].notna() & df[narrative_col].notna()].copy()
    df['cleaned_narrative'] = df[narrative_col].apply(clean_narrative)
    df = df[df['cleaned_narrative'].str.len() >= 20]
    return df.reset_index(drop=True)
