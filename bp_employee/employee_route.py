import os
from flask import Blueprint, render_template, request, redirect, url_for, flash

from auth.access import login_required, group_required
from database.sql_provider import SQLProvider
from model_route import model_route  # Универсальный исполнитель

bp_employee = Blueprint('bp_employee', __name__, template_folder='templates')
provider = SQLProvider(os.path.join(os.path.dirname(__file__), 'sql'))

@bp_employee.route('/', methods=['GET'])
@login_required
@group_required
def employee_list():
    result_info = model_route(provider, {}, 'select_employees.sql')
    if result_info.status:
        employees = result_info.result
        columns = ['employee_id', 'last_name', 'address', 'birth_date', 'position', 'hire_date', 'department_id']
        employees = [dict(zip(columns, row)) for row in employees]
    else:
        flash('Ошибка получения списка сотрудников', 'error')
        employees = []

    return render_template('employee_list.html', employees=employees)

@bp_employee.route('/add', methods=['GET', 'POST'])
@login_required
@group_required
def employee_add():
    if request.method == 'GET':
        return render_template('employee_add.html')

    elif request.method == 'POST':
        action = request.form.get('action')
        if action == 'cancel':
            flash('Добавление отменено', 'info')
            return redirect(url_for('bp_employee.employee_list'))

        # Добавляем нового сотрудника
        last_name = request.form.get('last_name')
        address = request.form.get('address')
        birth_date = request.form.get('birth_date')
        position = request.form.get('position')
        hire_date = request.form.get('hire_date')
        department_id = request.form.get('department_id')

        if not all([last_name, position, hire_date, department_id]):
            flash('Заполните обязательные поля', 'error')
            return render_template('employee_add.html')

        user_input = {
            'last_name': last_name,
            'address': address,
            'birth_date': birth_date,
            'position': position,
            'hire_date': hire_date,
            'department_id': department_id
        }
        result_info = model_route(provider, user_input, 'insert_employee.sql')
        if result_info.status:
            flash('Сотрудник добавлен', 'success')
        else:
            flash('Ошибка добавления сотрудника', 'error')

        return redirect(url_for('bp_employee.employee_list'))

@bp_employee.route('/edit/<int:employee_id>', methods=['GET', 'POST'])
@login_required
@group_required
def employee_edit(employee_id):
    if request.method == 'GET':
        user_input = {'employee_id': employee_id}
        result_info = model_route(provider, user_input, 'select_employee_by_id.sql')
        if result_info.status:
            employee = result_info.result
            if not employee:
                flash('Сотрудник не найден', 'error')
                return redirect(url_for('bp_employee.employee_list'))
            columns = ['employee_id', 'last_name', 'address', 'birth_date', 'position', 'hire_date', 'department_id']
            employee = dict(zip(columns, employee))
        else:
            flash('Ошибка получения данных сотрудника', 'error')
            return redirect(url_for('bp_employee.employee_list'))

        return render_template('employee_edit.html', employee=employee)

    elif request.method == 'POST':
        action = request.form.get('action')
        if action == 'cancel':
            flash('Изменения не сохранены', 'info')
            return redirect(url_for('bp_employee.employee_list'))

        # Сохраняем изменения
        last_name = request.form.get('last_name')
        address = request.form.get('address')
        birth_date = request.form.get('birth_date')
        position = request.form.get('position')
        hire_date = request.form.get('hire_date')
        department_id = request.form.get('department_id')

        user_input = {
            'last_name': last_name,
            'address': address,
            'birth_date': birth_date,
            'position': position,
            'hire_date': hire_date,
            'department_id': department_id,
            'employee_id': employee_id
        }
        result_info = model_route(provider, user_input, 'update_employee.sql')
        if result_info.status:
            flash('Изменения сохранены', 'success')
        else:
            flash('Ошибка сохранения изменений', 'error')

        return redirect(url_for('bp_employee.employee_list'))

@bp_employee.route('/delete/<int:employee_id>', methods=['POST'])
@login_required
@group_required
def employee_delete(employee_id):
    user_input = {'employee_id': employee_id}
    result_info = model_route(provider, user_input, 'delete_employee.sql')
    if result_info.status:
        flash('Сотрудник удален', 'success')
    else:
        flash('Ошибка удаления сотрудника', 'error')

    return redirect(url_for('bp_employee.employee_list'))