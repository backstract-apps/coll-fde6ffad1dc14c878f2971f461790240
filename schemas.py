from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Companies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    business_type: Optional[str]=None


class ReadCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    business_type: Optional[str]=None
    class Config:
        from_attributes = True


class Contacts(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None


class ReadContacts(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    name: Optional[str]=None
    details: Optional[str]=None


class ReadEmployees(BaseModel):
    name: Optional[str]=None
    details: Optional[str]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    type: Optional[str]=None
    description: Optional[str]=None


class ReadInteractions(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    type: Optional[str]=None
    description: Optional[str]=None
    class Config:
        from_attributes = True


class Opportunities(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    value: Optional[float]=None
    stage: Optional[str]=None


class ReadOpportunities(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    value: Optional[float]=None
    stage: Optional[str]=None
    class Config:
        from_attributes = True




class PostCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    business_type: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompaniesCompanyId(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    business_type: Optional[str]=None

    class Config:
        from_attributes = True



class PostContacts(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactsContactId(BaseModel):
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    name: Optional[str]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesEmployeeId(BaseModel):
    employee_id: Optional[int]=None
    name: Optional[str]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    type: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutInteractionsInteractionId(BaseModel):
    interaction_id: Optional[int]=None
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    type: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PostOpportunities(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    value: Optional[Any]=None
    stage: Optional[str]=None

    class Config:
        from_attributes = True



class PutOpportunitiesOpportunityId(BaseModel):
    opportunity_id: Optional[int]=None
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    employee_id: Optional[int]=None
    value: Optional[Any]=None
    stage: Optional[str]=None

    class Config:
        from_attributes = True

