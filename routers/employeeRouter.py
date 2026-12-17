from fastapi import APIRouter, Response
from models.employeeModel import employee
from controllers.employeeController import create_employee_controller, get_employee_controller, update_employee_controller, delete_employee_controller, get_employees_id_controller

employeeRouter = APIRouter(
    prefix= '/employees',
    tags= ['employees']
)


# Create employee
@employeeRouter.post('/postemployees')
def create_employee(employee: employee, response: Response):
    return create_employee_controller(employee, response)

# Get employees
@employeeRouter.get('/getemployees')
def get_employees(response: Response):
    return get_employee_controller(response)

# Get employee by ID
@employeeRouter.get('/getemployee/{employeeid}')
def get_employees_id(employeeid: int, response: Response):
    return get_employees_id_controller(employeeid, response)

# Delete employee
@employeeRouter.delete('/deleteemployee/{employeeid}')
def delete_employee(employeeid: int, response: Response):
    return delete_employee_controller(employeeid, response)

# Update employee
@employeeRouter.put('/updateemployee/{employeeid}')
def update_employee(employeeid: int,updated_employee: employee, response: Response):
    return update_employee_controller(employeeid, updated_employee, response)
