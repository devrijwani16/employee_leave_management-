from fastapi import APIRouter, Response
from models.employeeModel import employee

employees = []
id = 0

def create_employee_controller(employee: employee, response: Response):
    global id
    try:
        id += 1
        employee.id = id
        employees.append(employee)
        response.status_code = 201
        return {'isSuccess':True, 'message' : 'employee Created Successfully', 'employee': employee}
    except Exception as e:
        print(e)
        response.status_code = 500
        return{'isSuccess' : False, 'message' : str(e)}

def get_employees_id_controller(employeeid: int, response: Response):
    try:
        response.status_code = 200
        for employee in employees:
            if employee.id == employeeid:
                return {'isSuccess': True, 'employee': employee}

        response.status_code = 404
        return {'isSuccess':False, 'message' : 'employee not found'}
    except Exception as e:
        print(e)
        response.status_code = 500
        return{'isSuccess' : False, 'message' : str(e)}

def get_employee_controller(response: Response):
    try:
        response.status_code = 200
        return {'isSuccess':True, 'message' : 'employee Display Successfully', 'employees': employees}
    except Exception as e:
        response.status_code = 500
        return{'isSuccess' : False, 'message' : str(e)}

def delete_employee_controller(employeeid:int, response:Response):
    try:
        response.status_code = 200
        for employee in employees:
            if employee.id == employeeid:
                employees.remove(employee)
                return {'isSuccess' : True, 'messege' : 'employee deleted successfully'}
        response.status_code = 404
        return {'message' : 'employee not found', 'isSuccess' : False}
    except Exception as e:
        print(e)
        response.status_code = 500
        return{'isSuccess' : False, 'message' : 'Error Creating employee'}

def update_employee_controller(employeeid: int,updated_employee: employee, response: Response):
    try:
        response.status_code = 200
        for employee in employees:
            if employee.id == employeeid:
                employee.employee_name = updated_employee.employee_name
                employee.leave_type = updated_employee.leave_type
                employee.days = updated_employee.days

                return {'isSuccess': True, 'message': 'employee Updated Successfully', 'employee': employee}

        response.status_code = 404
        return {'isSuccess': False, 'message': 'employee not found'}

    except Exception as e:
        response.status_code = 500
        return {'isSuccess': False, 'message': str(e)}

