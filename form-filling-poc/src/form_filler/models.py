from __future__ import annotations
from pydantic import BaseModel, Field
from typing import Optional, List, Any, Dict


class ProviderPersonalInfo(BaseModel):
    id: str
    full_name: Optional[str] = None
    first_name: Optional[str] = None
    middle_name: Optional[str] = None
    last_name: Optional[str] = None
    suffix: Optional[str] = None
    home_street_address_1: Optional[str] = None
    home_street_address_2: Optional[str] = None
    home_city: Optional[str] = None
    home_state: Optional[str] = None
    home_zip_code: Optional[str] = None
    primary_email_address: Optional[str] = None
    primary_phone: Optional[str] = None
    individual_npi: Optional[str] = None
    caqh_id: Optional[str] = None
    gender: Optional[str] = None
    birth_date: Optional[str] = None
    birth_city: Optional[str] = None
    birth_state: Optional[str] = None
    us_citizen: Optional[bool] = None
    ssn: Optional[str] = None


class LicenseItem(BaseModel):
    state: Optional[str] = None
    number: Optional[str] = None
    issue_date: Optional[str] = None
    expiration_date: Optional[str] = None
    license_type: Optional[str] = None


class CertificationItem(BaseModel):
    speciality: Optional[str] = None
    certifying_board_name: Optional[str] = None
    initial_date: Optional[str] = None
    expiration_date: Optional[str] = None
    speciality_level: Optional[str] = None


class EmploymentItem(BaseModel):
    employer_name: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    currently_employed: Optional[bool] = None


class LiabilityInsuranceItem(BaseModel):
    policy_number: Optional[str] = None
    name: Optional[str] = None
    current_effective_date: Optional[str] = None
    current_expiration_date: Optional[str] = None


class ProviderProfile(BaseModel):
    personal: ProviderPersonalInfo
    licenses: List[LicenseItem] = Field(default_factory=list)
    certifications: List[CertificationItem] = Field(default_factory=list)
    employments: List[EmploymentItem] = Field(default_factory=list)
    insurances: List[LiabilityInsuranceItem] = Field(default_factory=list)
    raw: Dict[str, Any] = Field(default_factory=dict)