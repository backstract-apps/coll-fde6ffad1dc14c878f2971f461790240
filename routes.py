from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/companies/')
async def get_companies(db: Session = Depends(get_db)):
    try:
        return await service.get_companies(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/companies/company_id/')
async def get_companies_company_id(company_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_companies_company_id(db, company_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/companies/')
async def post_companies(raw_data: schemas.PostCompanies, db: Session = Depends(get_db)):
    try:
        return await service.post_companies(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/companies/company_id/')
async def put_companies_company_id(raw_data: schemas.PutCompaniesCompanyId, db: Session = Depends(get_db)):
    try:
        return await service.put_companies_company_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/companies/company_id/')
async def delete_companies_company_id(company_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_companies_company_id(db, company_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/contacts/')
async def get_contacts(db: Session = Depends(get_db)):
    try:
        return await service.get_contacts(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/contacts/contact_id/')
async def get_contacts_contact_id(contact_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_contacts_contact_id(db, contact_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/contacts/')
async def post_contacts(raw_data: schemas.PostContacts, db: Session = Depends(get_db)):
    try:
        return await service.post_contacts(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/contacts/contact_id/')
async def put_contacts_contact_id(raw_data: schemas.PutContactsContactId, db: Session = Depends(get_db)):
    try:
        return await service.put_contacts_contact_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/contacts/contact_id/')
async def delete_contacts_contact_id(contact_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_contacts_contact_id(db, contact_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/employees/')
async def get_employees(db: Session = Depends(get_db)):
    try:
        return await service.get_employees(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/employees/employee_id/')
async def get_employees_employee_id(employee_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_employees_employee_id(db, employee_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/employees/')
async def post_employees(raw_data: schemas.PostEmployees, db: Session = Depends(get_db)):
    try:
        return await service.post_employees(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/employees/employee_id/')
async def put_employees_employee_id(raw_data: schemas.PutEmployeesEmployeeId, db: Session = Depends(get_db)):
    try:
        return await service.put_employees_employee_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/employees/employee_id/')
async def delete_employees_employee_id(employee_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_employees_employee_id(db, employee_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/')
async def get_interactions(db: Session = Depends(get_db)):
    try:
        return await service.get_interactions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/interaction_id/')
async def get_interactions_interaction_id(interaction_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_interactions_interaction_id(db, interaction_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/interactions/')
async def post_interactions(raw_data: schemas.PostInteractions, db: Session = Depends(get_db)):
    try:
        return await service.post_interactions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/interactions/interaction_id/')
async def put_interactions_interaction_id(raw_data: schemas.PutInteractionsInteractionId, db: Session = Depends(get_db)):
    try:
        return await service.put_interactions_interaction_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/interactions/interaction_id/')
async def delete_interactions_interaction_id(interaction_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_interactions_interaction_id(db, interaction_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/opportunities/')
async def get_opportunities(db: Session = Depends(get_db)):
    try:
        return await service.get_opportunities(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/opportunities/opportunity_id/')
async def get_opportunities_opportunity_id(opportunity_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_opportunities_opportunity_id(db, opportunity_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/opportunities/')
async def post_opportunities(raw_data: schemas.PostOpportunities, db: Session = Depends(get_db)):
    try:
        return await service.post_opportunities(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/opportunities/opportunity_id/')
async def put_opportunities_opportunity_id(raw_data: schemas.PutOpportunitiesOpportunityId, db: Session = Depends(get_db)):
    try:
        return await service.put_opportunities_opportunity_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/opportunities/opportunity_id/')
async def delete_opportunities_opportunity_id(opportunity_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_opportunities_opportunity_id(db, opportunity_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

