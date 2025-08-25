from __future__ import annotations
from typing import List, Dict, Any


def summarize(audit: List[Dict[str, Any]]):
    filled = []
    missing = []
    low_conf = []


    for row in audit:
        c = row['confidence']
        if row['value'] in (None, ''):
            missing.append(row)
        elif c < 0.7:
            low_conf.append(row)
            filled.append(row)
        else:
            filled.append(row)


    return {'filled_count': len(filled), 'missing_count': len(missing), 'low_conf_count': len(low_conf),
    'filled': filled, 'missing': missing, 'low_conf': low_conf}