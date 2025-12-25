import json

from flask import Flask, render_template, current_app, session

from auth.access import login_required
from bp_access.access_route import blueprint_auth
from bp_query.query_route import blueprint_query
from bp_report.report_route import blueprint_reports
from bp_employee.employee_route import bp_employee  # Новый blueprint

app = Flask(__name__)

with open('../data/db_config.json') as f:  # Считываем файл в переменную f
    app.config['db_config'] = json.load(f)  # Добавляем ключ в конфиг

with open('../data/access.json') as f:
    app.config['db_access'] = json.load(f)

app.register_blueprint(blueprint_query, url_prefix='/query')
app.register_blueprint(blueprint_auth, url_prefix='/auth')
app.register_blueprint(blueprint_reports, url_prefix='/reports')
app.register_blueprint(bp_employee, url_prefix='/employee')  # Новый

app.secret_key = 'my secret key'

@app.route('/')
@login_required
def main_menu():
    user_group = session.get('user_group', '')
    access_config = current_app.config['db_access']
    has_query_access = user_group in access_config and 'bp_query' in access_config[user_group]
    has_report_access = user_group in access_config and 'bp_report' in access_config[user_group]
    has_employee_access = user_group in access_config and 'bp_employee' in access_config[user_group]
    return render_template('main_menu.html',
                           has_query_access=has_query_access,
                           has_report_access=has_report_access,
                           has_employee_access=has_employee_access,
                           user_group=user_group)

@app.route('/exit')
def system_exit():
    return render_template('exit.html')

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5002, debug=True)