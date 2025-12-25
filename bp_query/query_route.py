import os
from flask import Blueprint, render_template, request

from auth.access import login_required, group_required
from database.sql_provider import SQLProvider
from model_route import model_route

blueprint_query = Blueprint('bp_query', __name__, template_folder='templates')
provider = SQLProvider(os.path.join(os.path.dirname(__file__), 'sql'))

@blueprint_query.route('/', methods=['GET'])
@login_required
@group_required
def query_handler():
    return render_template('query_menu.html')

@blueprint_query.route('/department', methods=['GET'])
@login_required
@group_required
def department_handler():
    return render_template('query.html', query_type='department', query_type_text='Сотрудники по отделу')

@blueprint_query.route('/limit', methods=['GET'])
@login_required
@group_required
def limit_handler():
    return render_template('query.html', query_type='limit', query_type_text='Телефоны по лимиту')

@blueprint_query.route('/execute', methods=['POST'])
def query_result_handler():
    user_input = request.form
    query_type = user_input.get('query_type', 'department')
    sql_files = {
        'department': 'employees_by_department.sql',
        'limit': 'phones_by_limit.sql'
    }
    sql_file = sql_files.get(query_type, 'employees_by_department.sql')
    result_info = model_route(provider, user_input, sql_file)
    if result_info.status:
        results = result_info.result
        titles = {
            'department': 'Сотрудники по отделу',
            'limit': 'Телефоны по лимиту'
        }
        title = titles.get(query_type, 'Результат запроса')

        if results:
            return render_template('dynamic.html', title=title, results=results)
        else:
            return render_template('dynamic.html', title=title, results=[], message='Ничего не найдено')
    else:
        return 'Что-то пошло не так('