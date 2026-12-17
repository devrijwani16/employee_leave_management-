


from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from routers import employeeRouter
from routers.employeeRouter import employeeRouter

app = FastAPI()
app.include_router(employeeRouter)

@app.get("/")
def home():
    return RedirectResponse(url="/docs")


# git branch
# git checkout -b feature
# git push -u origin feature

