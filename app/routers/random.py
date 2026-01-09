from fastapi import APIRouter, Query, HTTPException, Depends
from app.schemas.random import (
    HealthResponse,
    RandomResponse,
    RandomBetweenResponse,
    RandomBetweenRequest,
    RandomGenerateRequest
)
from app.services import random_service

router = APIRouter(
    prefix="/random",
    tags=["Random"])

@router.get("/health",response_model=HealthResponse)
def health_check():
    return {"status":"ok"}

@router.get("/single/{max_value}",response_model=RandomResponse) #--- path parameter
def get_random_number(max_value: int):
    try:
        number = random_service.generate_single(max_value)
    
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    return {
        "max_value": max_value,
        "random_number": number
    }

@router.get("/between",response_model=RandomBetweenResponse) #GET /random-between?min_value=5&max_value=20--- query parameter
def get_random_between(
    min_value: int = Query(..., ge=1),
    max_value: int = Query(..., le=100)
):
    try:
        number = random_service.generate_between(min_value, max_value)

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    return {
        "min_value": min_value,
        "max_value": max_value,
        "random_number":number
    }

@router.get("/between-schema",response_model= RandomBetweenResponse)  #---request schemas to validate and structure incoming data, separating validation concerns from business logic and keeping APIs scalable and maintainable
def get_random_between_schema(
    params: RandomBetweenRequest= Depends()
):
    try:
        number = random_service.generate_between(
            params.min_value,
            params.max_value
        )
    
    except ValueError as e:
         raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    return {
        "min_value": params.min_value,
        "max_value": params.max_value,
        "random_number": number
    }

@router.post("/generate",response_model=RandomBetweenResponse)
def generate_random_number(payload: RandomGenerateRequest):
    try:
        number = random_service.generate_between(
            payload.min_value, 
            payload.max_value
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    return {
        "min_value": payload.min_value,
        "max_value": payload.max_value,
        "random_number": number
    }