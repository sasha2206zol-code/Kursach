SELECT report_id, total_amount
FROM payment_reports
WHERE report_month = %s AND report_year = %s;