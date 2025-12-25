SELECT e.last_name, e.position, d.department_name, cp.phone_number
FROM employees e
JOIN departments d ON e.department_id = d.department_id
JOIN corporate_phones cp ON e.employee_id = cp.employee_id
WHERE d.department_id = %s;