# from urllib import 
from fastapi import FastAPI, Response
from pydantic import BaseModel , Field
from typing import Optional

app = FastAPI()


class employee(BaseModel):
    id: Optional[int] = None
    employee_name: str
    leave_type: str
    days: int = Field(..., gt=0, description="Number of leave days must be greater than zero")
