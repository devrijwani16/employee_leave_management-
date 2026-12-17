# pip install fastapi uvicorn pydantic
# uvicorn main:app --reload

#Remove-Item -Recurse -Force __pycache__

#git init then # git add .

# "Renamed main.py to employee_crud.py" //  uvicorn employee_crud:app --reload

from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from routers import employeeRouter
from routers.employeeRouter import employeeRouter

app = FastAPI()
app.include_router(employeeRouter)

# render try to run on https://employee-curd.onrender.com 
@app.get("/")
def home():
    return RedirectResponse(url="/docs")


# git branch
# git checkout -b feature
# git push -u origin feature

