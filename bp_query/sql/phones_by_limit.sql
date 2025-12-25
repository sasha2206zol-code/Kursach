SELECT cp.phone_number, cp.limit_rub, e.last_name
FROM corporate_phones cp
JOIN employees e ON cp.employee_id = e.employee_id
WHERE cp.limit_rub BETWEEN %s AND %s
ORDER BY cp.limit_rub;