SELECT employee_id, last_name, address, birth_date, position, hire_date, department_id
FROM employees
WHERE employee_id = %s;