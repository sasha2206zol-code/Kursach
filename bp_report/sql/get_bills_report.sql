SELECT report_id, total_amount
FROM bill_reports
WHERE report_month = %s AND report_year = %s;