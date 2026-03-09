import frappe


def execute(filters=None):
    filters = filters or {}

    columns = get_columns()
    data = get_data(filters)

    return columns, data


def get_columns():
    return [
        {
            "label": "Party Type",
            "fieldname": "party_type",
            "fieldtype": "Data",
            "width": 120
        },
        {
            "label": "Party",
            "fieldname": "party",
            "fieldtype": "Dynamic Link",
            "options": "party_type",
            "width": 200
        },
        {
            "label": "Debit (USD)",
            "fieldname": "debit_usd",
            "fieldtype": "Currency",
            "options": "currency",
            "width": 180
        },
        {
            "label": "Credit (USD)",
            "fieldname": "credit_usd",
            "fieldtype": "Currency",
            "options": "currency",
            "width": 180
        }
    ]



def get_data(filters):

    conditions = get_conditions(filters)

    return frappe.db.sql(f"""
    SELECT
        party_type,
        party,
        'USD' AS currency,

        SUM(debit_in_account_currency) AS debit_usd,
        SUM(credit_in_account_currency) AS credit_usd

    FROM `tabGL Entry`

    WHERE
        party_type IN ('Supplier','Customer')
        AND account_currency = 'USD'
        AND docstatus = 1
        {conditions}

    GROUP BY party_type, party
""", filters, as_dict=1)



def get_conditions(filters):

    conditions = ""

    if filters.get("from_date"):
        conditions += " AND posting_date >= %(from_date)s"

    if filters.get("to_date"):
        conditions += " AND posting_date <= %(to_date)s"

    if filters.get("company") and filters.get("company") != "All":
        conditions += " AND company = %(company)s"

    return conditions
