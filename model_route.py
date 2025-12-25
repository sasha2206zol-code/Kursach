from dataclasses import dataclass
from database.select import select_list, execute_modify  # Импорт из db_ops.py (или select.py, если не переименовали)

@dataclass
class ResultInfo:
    result: any = None
    status: bool = False
    err_message: str = ""

def model_route(provider, user_input: dict, sql_file='product.sql'):
    _sql = provider.get(sql_file)

    # === АВТОРИЗАЦИЯ ===
    if sql_file == 'auth.sql':
        params = [user_input.get('login', '')]
        try:
            raw_result = select_list(_sql, params)
            if not raw_result:
                return ResultInfo(status=False, err_message="Пользователь не найден")
            user_row = raw_result[0]  # (id, password, role)
            user_id, stored_password, role_name = user_row
            if stored_password == user_input.get('password', ''):
                return ResultInfo(
                    result={'id': user_id, 'role': role_name},
                    status=True,
                    err_message=''
                )
            else:
                return ResultInfo(status=False, err_message="Неверный пароль")
        except Exception as e:
            return ResultInfo(status=False, err_message=f"Ошибка БД: {e}")

    # === ОТЧЁТЫ (create и select) — точные имена файлов ===
    elif sql_file in ['create_report.sql', 'get_report.sql', 'create_bills_report.sql', 'get_bills_report.sql',
                      'create_payments_report.sql', 'get_payments_report.sql']:
        # Полные параметры: month и year
        month = user_input.get('month')
        year = user_input.get('year')
        if not month or not year:  # Валидация здесь, на всякий случай
            return ResultInfo(status=False, err_message="Отсутствует месяц или год")
        params = [month, year]
        try:
            if 'create' in sql_file:
                # Для create — это CALL процедуры, возвращает сообщение
                result = select_list(_sql, params)  # Или execute_modify, если процедура ничего не возвращает
            else:
                # Для get/select — обычный SELECT
                result = select_list(_sql, params)
            return ResultInfo(result=result, status=bool(result), err_message='' if result else 'Пустой результат')
        except Exception as e:
            return ResultInfo(result=None, status=False, err_message=str(e))

    # === СОТРУДНИКИ
    elif sql_file in ['select_employees.sql', 'select_employee_by_id.sql', 'insert_employee.sql', 'update_employee.sql', 'delete_employee.sql']:
        try:
            if sql_file == 'select_employees.sql':
                params = []
                result = select_list(_sql, params)
                return ResultInfo(result=result, status=bool(result), err_message='' if result else 'Пустой результат')
            elif sql_file == 'select_employee_by_id.sql':
                params = [user_input.get('employee_id')]
                result = select_list(_sql, params)
                result = result[0] if result else None
                return ResultInfo(result=result, status=bool(result), err_message='' if result else 'Пустой результат')
            elif sql_file == 'insert_employee.sql':
                keys = ['last_name', 'address', 'birth_date', 'position', 'hire_date', 'department_id']
                params = [user_input.get(k) for k in keys]
                status = execute_modify(_sql, params)
                return ResultInfo(status=status, err_message='' if status else 'Ошибка модификации БД')
            elif sql_file == 'update_employee.sql':
                keys = ['last_name', 'address', 'birth_date', 'position', 'hire_date', 'department_id', 'employee_id']
                params = [user_input.get(k) for k in keys]
                status = execute_modify(_sql, params)
                return ResultInfo(status=status, err_message='' if status else 'Ошибка модификации БД')
            elif sql_file == 'delete_employee.sql':
                keys = ['employee_id']
                params = [user_input.get(k) for k in keys]
                status = execute_modify(_sql, params)
                return ResultInfo(status=status, err_message='' if status else 'Ошибка модификации БД')
        except Exception as e:
            return ResultInfo(status=False, err_message=str(e))

    # === ЗАПРОСЫ (query) ===
    else:
        query_type = user_input.get('query_type', 'department')
        if query_type == 'department':
            params = [user_input.get('department_id', '')]
        elif query_type == 'limit':
            min_l = user_input.get('min_limit', 0) or 0
            max_l = user_input.get('max_limit', 100000) or 100000
            params = [min_l, max_l]
        else:
            params = []
        try:
            result = select_list(_sql, params)
            return ResultInfo(result=result, status=bool(result), err_message='' if result else 'Пустой результат')
        except Exception as e:
            return ResultInfo(result=None, status=False, err_message=str(e))