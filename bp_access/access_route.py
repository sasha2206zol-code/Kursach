import os
from flask import Blueprint, render_template, request, session, redirect

from database.sql_provider import SQLProvider
from model_route import model_route  # <-- это универсальный исполнитель

# ВАЖНО: сначала создаём блюпринт, потом вешаем на него роуты!
blueprint_auth = Blueprint('bp_auth', __name__, template_folder='templates')
provider = SQLProvider(os.path.join(os.path.dirname(__file__), 'sql'))


@blueprint_auth.route('/', methods=['GET'])
def auth_handler():
    return render_template('auth.html')


@blueprint_auth.route('/', methods=['POST'])
def auth_form_handler():
    login = request.form.get('login')
    password = request.form.get('password')

    if not login or not password:
        return render_template('error_auth.html')

    result_info = model_route(
        provider,
        {'login': login, 'password': password},
        'auth.sql'
    )

    if result_info.status:
        user_data = result_info.result  # {'id': 5, 'role': 'admin'}
        session['user_group'] = user_data['role']
        session['user_id'] = user_data['id']
        session['user_login'] = login
        return redirect('/')
    else:
        return render_template('error_auth.html')


@blueprint_auth.route('/logout')
def logout():
    session.pop('user_group', None)
    session.pop('user_id', None)
    session.pop('user_login', None)
    return redirect('/exit')