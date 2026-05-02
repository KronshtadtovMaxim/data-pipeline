import pandas as pd
import numpy as np

def get_dataset(): #генерация датасета со сломанными данными
    data = {
        'id': range(1, 101),
        'client_name': [f"Name_{i}" if i % 10 != 0 else None for i in range(100)],
        'category': ['Electronic', 'Food', '???', 'Auto'] * 25,
        'price': [str(i * 10.5) if i % 15 != 0 else "ERROR" for i in range(100)],
        'quantity': [i if i % 20 != 0 else "-5" for i in range(100)],
        'status': ['new', 'old', None, 'active'] * 25,
        'event_date': pd.date_range(start='2024-01-01', periods=100).astype(str),
        'valid_from': pd.Timestamp.now().isoformat(),
        'valid_to': pd.Timestamp.now().isoformat(),
        'is_active': ['1', '0', 'true', 'false'] * 25
    }
    return pd.DataFrame(data)