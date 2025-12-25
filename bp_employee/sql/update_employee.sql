UPDATE employees
SET last_name = %s, address = %s, birth_date = %s, position = %s, hire_date = %s, department_id = %s
WHERE employee_id = %s;