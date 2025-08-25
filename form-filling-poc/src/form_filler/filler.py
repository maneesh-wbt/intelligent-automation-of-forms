from __future__ import annotations
from typing import Any, Dict, List, Tuple
import json
from .models import ProviderProfile, ProviderPersonalInfo, LicenseItem, CertificationItem, EmploymentItem, LiabilityInsuranceItem
from .mapping_registry import load_mapping, MappingConfig, FieldMap
from .transform import apply_transform
from .confidence import score
from . import pdf_utils

def _dot_get(obj: Any, path: str) -> Any:
    # very small dot-path resolver (e.g., provider_personal_info.data.first_name)
    cur = obj
    for part in path.split('.'):
        if isinstance(cur, dict):
            cur = cur.get(part)
        elif isinstance(cur, list):
            try:
                idx = int(part)
                cur = cur[idx]
            except Exception:
                return None
        else:
            try:
                cur = getattr(cur, part)
            except Exception:
                return None
        if cur is None:
            return None
    return cur

def load_profile(json_path: str) -> ProviderProfile:
    raw = json.load(open(json_path, 'r'))
    # normalize core sections if paths exist
    pi = raw.get('provider_personal_info', {}).get('data', {})
    personal = ProviderPersonalInfo(**{k: pi.get(k) for k in ProviderPersonalInfo.model_fields.keys() if k != 'id'}, id=pi.get('id', raw.get('provider_id', 'unknown')))


    # licenses
    lic_list = raw.get('provider_licenses', {}).get('data', {}).get('results', [])
    licenses = [LicenseItem(state=i.get('state'), number=i.get('number'), issue_date=i.get('issue_date'), expiration_date=i.get('expiration_date'), license_type=i.get('license_type')) for i in lic_list]


    # certifications
    cert_list = raw.get('provider_certifications', {}).get('data', {}).get('results', [])
    certs = [CertificationItem(speciality=i.get('speciality'), certifying_board_name=i.get('certifying_board_name'), initial_date=i.get('initial_date'), expiration_date=i.get('expiration_date'), speciality_level=i.get('speciality_level')) for i in cert_list]


    # employments
    emp_list = raw.get('provider_employments', {}).get('data', {}).get('results', [])
    emps = [EmploymentItem(employer_name=i.get('employer_name'), start_date=i.get('start_date'), end_date=i.get('end_date'), currently_employed=i.get('currently_employed')) for i in emp_list]


    # insurances
    ins_list = raw.get('provider_liability_insurances', {}).get('data', {}).get('results', [])
    ins = [LiabilityInsuranceItem(policy_number=i.get('policy_number'), name=i.get('name'), current_effective_date=i.get('current_effective_date'), current_expiration_date=i.get('current_expiration_date')) for i in ins_list]


    return ProviderProfile(personal=personal, licenses=licenses, certifications=certs, employments=emps, insurances=ins, raw=raw)

def map_values(profile: ProviderProfile, mapping: MappingConfig):
    acro_values: Dict[str, Any] = {}
    overlays: List[Tuple[int, float, float, str, float]] = []
    audit: List[Dict[str, Any]] = []


    for fm in mapping.fields:
        raw_value = _dot_get(profile.raw, fm.json_path) if fm.json_path else None
        value = apply_transform(raw_value, fm.transform)


        s = score(value, fm.required)
        audit.append({
        'target': fm.target, 'json_path': fm.json_path, 'value': value,
        'confidence': s, 'required': fm.required, 'page': fm.page,
        'acro_field': fm.acro_field, 'rect': fm.rect
        })


        # Choose acro vs overlay
        if fm.acro_field:
            acro_values[fm.acro_field] = value or ''
        elif fm.rect:
            x, y = fm.rect[0], fm.rect[1]
            fs = 9.0 if len(fm.rect) < 3 else float(fm.rect[2])
            overlays.append((fm.page, x, y, value or '', fs))


    return acro_values, overlays, audit


def fill_pdf(pdf_path: str, out_path: str, profile: ProviderProfile, mapping_path: str, audit_out: str):
    mapping = load_mapping(mapping_path)
    acro_values, overlays, audit = map_values(profile, mapping)


    # Try AcroForm first
    fields = pdf_utils.list_acroform_fields(pdf_path)
    used_acro = False
    if fields and acro_values:
        used_acro = pdf_utils.write_acroform(pdf_path, out_path, acro_values)


    if not used_acro:
        pdf_utils.overlay_text(pdf_path, out_path, overlays)


    # save audit
    import json, pathlib
    pathlib.Path(audit_out).parent.mkdir(parents=True, exist_ok=True)
    with open(audit_out, 'w') as f:
        json.dump({'used_acroform': used_acro, 'audit': audit}, f, indent=2)


    return used_acro, len(overlays), audit