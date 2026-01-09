from pydantic import BaseModel, Field

class HealthResponse(BaseModel):
    status: str

class RandomResponse(BaseModel):
    max_value: int
    random_number: int

class RandomBetweenResponse(BaseModel):
    min_value: int
    max_value: int 
    random_number: int

class RandomBetweenRequest(BaseModel):
    min_value: int =Field(..., ge=1, description="Minimum value(>=1)")
    max_value: int =Field(...,le=100, description="Maximum value(<=100)")

class RandomGenerateRequest(BaseModel):
    min_value: int =Field(..., ge=1, description="Mininum value")
    max_value: int =Field(..., le=100, description="Maximum Value")
    