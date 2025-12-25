import os
from flask import Blueprint, render_template, request

from auth.access import login_required, group_required
from database.sql_provider import SQLProvider
from model_route import model_route

blueprint_reports = Blueprint('bp_report', __name__, template_folder='templates')
provider = SQLProvider(os.path.join(os.path.dirname(__file__), 'sql'))

@blueprint_reports.route('/', methods=['GET'])
@login_required
@group_required
def reports_menu_handle():
    return render_template('reports_menu.html')

# Overlimits (используем общие 'create_report.sql' и 'get_report.sql')
@blueprint_reports.route('/overlimits/create', methods=['GET'])
@login_required
@group_required
def create_overlimits_report_handle():
    return render_template('create_overlimits_report.html')

@blueprint_reports.route('/overlimits/create', methods=['POST'])
@login_required
@group_required
def create_overlimits_report_form():
    month = request.form.get('month')
    year = request.form.get('year')
    if not month or not year:
        return render_template('create_overlimits_report.html', message='Заполните месяц и год отчёта')
    user_input = {'month': month, 'year': year}
    result_info = model_route(provider, user_input, 'create_report.sql')  # Реальное имя для overlimits create
    if result_info.status:
        message = result_info.result[0][0] if result_info.result and result_info.result[0] else 'Отчёт успешно создан'
    else:
        message = result_info.err_message or 'Ошибка создания отчёта'
    return render_template('create_overlimits_report.html', message=message)

@blueprint_reports.route('/overlimits/show', methods=['GET'])
@login_required
@group_required
def show_overlimits_report_handle():
    return render_template('show_overlimits_report.html')

@blueprint_reports.route('/overlimits/show', methods=['POST'])
@login_required
@group_required
def show_overlimits_report_form():
    month = request.form.get('month')
    year = request.form.get('year')
    if not month or not year:
        return render_template('show_overlimits_report.html', message='Заполните месяц и год отчёта')
    user_input = {'month': month, 'year': year}
    result_info = model_route(provider, user_input, 'get_report.sql')  # Реальное имя для overlimits show
    if result_info.status:
        reports = result_info.result
        report_title = 'Отчёт по превышениям'
        return render_template('report_result.html', report_title=report_title, reports=reports, columns=['Телефон', 'Сумма превышения (руб)', 'Дата оплаты'])
    else:
        return render_template('show_overlimits_report.html', message=result_info.err_message or 'Отчёт не найден')

# Bills
@blueprint_reports.route('/bills/create', methods=['GET'])
@login_required
@group_required
def create_bills_report_handle():
    return render_template('create_bills_report.html')

@blueprint_reports.route('/bills/create', methods=['POST'])
@login_required
@group_required
def create_bills_report_form():
    month = request.form.get('month')
    year = request.form.get('year')
    if not month or not year:
        return render_template('create_bills_report.html', message='Заполните месяц и год отчёта')
    user_input = {'month': month, 'year': year}
    result_info = model_route(provider, user_input, 'create_bills_report.sql')  # Реальное имя
    if result_info.status:
        message = result_info.result[0][0] if result_info.result and result_info.result[0] else 'Отчёт успешно создан'
    else:
        message = result_info.err_message or 'Ошибка создания отчёта'
    return render_template('create_bills_report.html', message=message)

@blueprint_reports.route('/bills/show', methods=['GET'])
@login_required
@group_required
def show_bills_report_handle():
    return render_template('show_bills_report.html')

@blueprint_reports.route('/bills/show', methods=['POST'])
@login_required
@group_required
def show_bills_report_form():
    month = request.form.get('month')
    year = request.form.get('year')
    if not month or not year:
        return render_template('show_bills_report.html', message='Заполните месяц и год отчёта')
    user_input = {'month': month, 'year': year}
    result_info = model_route(provider, user_input, 'get_bills_report.sql')  # Реальное имя
    if result_info.status:
        reports = result_info.result
        report_title = 'Отчёт по счетам'
        return render_template('report_result.html', report_title=report_title, reports=reports, columns=['ID отчета', 'Общая сумма (руб)'])
    else:
        return render_template('show_bills_report.html', message=result_info.err_message or 'Отчёт не найден')

# Payments
@blueprint_reports.route('/payments/create', methods=['GET'])
@login_required
@group_required
def create_payments_report_handle():
    return render_template('create_payments_report.html')

@blueprint_reports.route('/payments/create', methods=['POST'])
@login_required
@group_required
def create_payments_report_form():
    month = request.form.get('month')
    year = request.form.get('year')
    if not month or not year:
        return render_template('create_payments_report.html', message='Заполните месяц и год отчёта')
    user_input = {'month': month, 'year': year}
    result_info = model_route(provider, user_input, 'create_payments_report.sql')  # Реальное имя
    if result_info.status:
        message = result_info.result[0][0] if result_info.result and result_info.result[0] else 'Отчёт успешно создан'
    else:
        message = result_info.err_message or 'Ошибка создания отчёта'
    return render_template('create_payments_report.html', message=message)

@blueprint_reports.route('/payments/show', methods=['GET'])
@login_required
@group_required
def show_payments_report_handle():
    return render_template('show_payments_report.html')

@blueprint_reports.route('/payments/show', methods=['POST'])
@login_required
@group_required
def show_payments_report_form():
    month = request.form.get('month')
    year = request.form.get('year')
    if not month or not year:
        return render_template('show_payments_report.html', message='Заполните месяц и год отчёта')
    user_input = {'month': month, 'year': year}
    result_info = model_route(provider, user_input, 'get_payments_report.sql')  # Реальное имя
    if result_info.status:
        reports = result_info.result
        report_title = 'Отчёт по платежам'
        return render_template('report_result.html', report_title=report_title, reports=reports, columns=['ID отчета', 'Общая сумма (руб)'])
    else:
        return render_template('show_payments_report.html', message=result_info.err_message or 'Отчёт не найден')