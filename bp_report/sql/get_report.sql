SELECT phone_number, over_amount, payment_date
FROM overlimits
WHERE over_month = %s AND over_year = %s;