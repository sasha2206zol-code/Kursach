SELECT
    iu.user_id,
    iu.password,
    r.role_name AS role
FROM internal_users iu
JOIN roles r ON iu.role_id = r.role_id
WHERE iu.login = %s;