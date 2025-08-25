from __future__ import annotations
from ruamel.yaml import YAML
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


yaml = YAML(typ='safe')


class FieldMap(BaseModel):
    target: str # Human label
    json_path: str # dot path (not full JSONPath to keep simple)
    required: bool = False
    page: int = 1
    acro_field: Optional[str] = None # If AcroForm present
    rect: Optional[list] = None # [x_frac, y_frac, width_frac, height_frac] or [x_frac, y_frac]
    transform: Optional[str] = None # e.g., 'upper', 'date:mm/dd/yyyy'
    format: Optional[str] = None # e.g., 'phone', 'zip'
    note: Optional[str] = None


class MappingConfig(BaseModel):
    form_id: str
    version: str = "1.0"
    fields: List[FieldMap]
    metadata: Dict[str, Any] = Field(default_factory=dict)


def load_mapping(path: str) -> MappingConfig:
    data = yaml.load(open(path, 'r'))
    return MappingConfig(**data)