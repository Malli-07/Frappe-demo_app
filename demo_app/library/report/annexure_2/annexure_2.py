# import frappe
# from datetime import date
# import calendar
# from collections import defaultdict
# from frappe.utils import getdate


# ACCOUNT_PATTERN = "Provident Fund%"
# FUND_NAME = "Provident Fund"


# def execute(filters=None):
#     filters = filters or {}
#     columns = get_columns()
#     data = get_data(filters)
#     return columns, data



# def get_columns():
#     return [
#         {"label": "Month", "fieldname": "month", "fieldtype": "Data", "width": 150},
#         {"label": "Nature of Fund", "fieldname": "nature_of_fund", "fieldtype": "Data", "width": 180},
#         {"label": "Sum Received From Employees", "fieldname": "employee_sum", "fieldtype": "Currency", "width": 200},
#         {"label": "Due Date for Payment", "fieldname": "due_date", "fieldtype": "Date", "width": 160},
#         {"label": "Actual Amount Paid", "fieldname": "actual_paid", "fieldtype": "Currency", "width": 180},
#         {"label": "Actual Payment Date", "fieldname": "payment_date", "fieldtype": "Date", "width": 160},
#         {"label": "Late Payment", "fieldname": "late_payment", "fieldtype": "Data", "width": 150},
#         {"label": "Non Payment", "fieldname": "non_payment", "fieldtype": "Data", "width": 150},
#     ]



# def get_data(filters):

#     company = filters.get("company")
#     from_date = filters.get("from_date")
#     to_date = filters.get("to_date")

#     if not company:
#         frappe.throw("Company is required")

#     if not from_date or not to_date:
#         frappe.throw("From Date and To Date are required")

#     from_date = getdate(from_date)
#     to_date = getdate(to_date)

   
#     raw_data = frappe.db.sql("""
#         SELECT posting_date, credit AS amount
#         FROM `tabGL Entry`
#         WHERE account LIKE %s
#         AND credit > 0
#         AND company = %s
#         AND posting_date BETWEEN %s AND %s
#     """, (ACCOUNT_PATTERN, company, from_date, to_date), as_dict=1)

    
#     grouped = defaultdict(lambda: {"amount": 0, "payment_date": None})

#     for row in raw_data:
#         key = (row.posting_date.year, row.posting_date.month)
#         grouped[key]["amount"] += row.amount

#         if not grouped[key]["payment_date"] or row.posting_date > grouped[key]["payment_date"]:
#             grouped[key]["payment_date"] = row.posting_date

   
#     final_data = []
#     current_date = from_date.replace(day=1)

#     while current_date <= to_date:

#         year = current_date.year
#         month = current_date.month
#         key = (year, month)

#         amount = grouped[key]["amount"] if key in grouped else 0
#         payment_date = grouped[key]["payment_date"] if key in grouped else None

        
#         if month == 12:
#             due_date = date(year + 1, 1, 15)
#         else:
#             due_date = date(year, month + 1, 15)

#         final_data.append({
#             "month": f"{calendar.month_name[month]} {year}",  
#             "nature_of_fund": FUND_NAME,
#             "employee_sum": amount,
#             "due_date": due_date,
#             "actual_paid": amount,
#             "payment_date": payment_date
#         })

       
#         if month == 12:
#             current_date = current_date.replace(year=year + 1, month=1)
#         else:
#             current_date = current_date.replace(month=month + 1)

#     return final_data
import frappe
from datetime import date
import calendar
from collections import defaultdict
from frappe.utils import getdate

ACCOUNT_PATTERN = "Provident Fund%"
FUND_NAME = "Provident Fund"


def execute(filters=None):
    filters = filters or {}

    columns = get_columns()
    data = get_data(filters)

    return columns, data


def get_columns():
    return [
        {"label": "Month", "fieldname": "month", "fieldtype": "Data", "width": 150},
        {"label": "Nature of Fund", "fieldname": "nature_of_fund", "fieldtype": "Data", "width": 180},
        {"label": "Sum Received From Employees", "fieldname": "employee_sum", "fieldtype": "Currency", "width": 200},
        {"label": "Due Date for Payment", "fieldname": "due_date", "fieldtype": "Date", "width": 160},
        {"label": "Actual Amount Paid", "fieldname": "actual_paid", "fieldtype": "Currency", "width": 180},
        {"label": "Actual Payment Date", "fieldname": "payment_date", "fieldtype": "Date", "width": 160},
        {"label": "Late Payment", "fieldname": "late_payment", "fieldtype": "Data", "width": 150},
        {"label": "Non Payment", "fieldname": "non_payment", "fieldtype": "Data", "width": 150},
    ]


def get_data(filters):

    company = filters.get("company")
    from_date = getdate(filters.get("from_date"))
    to_date = getdate(filters.get("to_date"))

    if not from_date or not to_date:
        frappe.throw("From Date and To Date are required")

    conditions = ""
    params = [ACCOUNT_PATTERN]

    # If specific company selected
    if company and company != "All":
        conditions += " AND company = %s"
        params.append(company)

    params.extend([from_date, to_date])

    raw_data = frappe.db.sql(f"""
        SELECT posting_date, credit AS amount
        FROM `tabGL Entry`
        WHERE account LIKE %s
        AND credit > 0
        {conditions}
        AND posting_date BETWEEN %s AND %s
    """, params, as_dict=1)

    grouped = defaultdict(lambda: {"amount": 0, "payment_date": None})

    for row in raw_data:
        key = (row.posting_date.year, row.posting_date.month)

        grouped[key]["amount"] += row.amount

        if not grouped[key]["payment_date"] or row.posting_date > grouped[key]["payment_date"]:
            grouped[key]["payment_date"] = row.posting_date

    final_data = []

    current_date = from_date.replace(day=1)

    while current_date <= to_date:

        year = current_date.year
        month = current_date.month
        key = (year, month)

        amount = grouped[key]["amount"] if key in grouped else 0
        payment_date = grouped[key]["payment_date"] if key in grouped else None

        # Due date = 15th of next month
        if month == 12:
            due_date = date(year + 1, 1, 15)
        else:
            due_date = date(year, month + 1, 15)

        final_data.append({
            "month": f"{calendar.month_name[month]} {year}",
            "nature_of_fund": FUND_NAME,
            "employee_sum": amount,
            "due_date": due_date,
            "actual_paid": amount,
            "payment_date": payment_date,
            "late_payment": "",
            "non_payment": ""
        })

        # Move to next month
        if month == 12:
            current_date = current_date.replace(year=year + 1, month=1)
        else:
            current_date = current_date.replace(month=month + 1)

    return final_data