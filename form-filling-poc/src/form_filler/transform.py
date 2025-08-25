from __future__ import annotations
from datetime import datetime
from typing import Optional


def apply_transform(value: Optional[str], transform: Optional[str]) -> Optional[str]:
    if value is None or transform is None:
        return value
    if transform == 'upper':
        return value.upper()
    if transform == 'lower':
        return value.lower()
    if transform.startswith('date:'):
        fmt = transform.split(':', 1)[1]
        # try multiple parse formats
        for try_fmt in ('%Y-%m-%d', '%Y-%m-%dT%H:%M:%SZ', '%Y-%m-%dT%H:%M:%S', '%m/%d/%Y', '%Y-%m', '%Y'):
            try:
                dt = datetime.strptime(value[:19], try_fmt) # slice just in case
                return dt.strftime(fmt)
            except Exception:
                pass
        return value
    return value