import frappe


def execute(filters=None):
    filters = filters or {}

    columns = get_columns()
    data = get_data(filters)

    return columns, data


# -------------------------------
# Columns
# -------------------------------
def get_columns():
    return [
        {"label": "Party Type", "fieldname": "party_type", "fieldtype": "Data", "width": 120},
        {"label": "Party", "fieldname": "party", "fieldtype": "Dynamic Link", "options": "party_type", "width": 200},
        {"label": "Total Debit (USD)", "fieldname": "debit_usd", "fieldtype": "Currency", "width": 180},
        {"label": "Total Credit (USD)", "fieldname": "credit_usd", "fieldtype": "Currency", "width": 180},
    ]


# -------------------------------
# Data
# -------------------------------
def get_data(filters):

    conditions = get_conditions(filters)

    return frappe.db.sql(f"""
        SELECT
            party_type,
            party,

            SUM(
                CASE
                    WHEN account_currency = 'USD'
                        THEN debit_in_account_currency
                    ELSE 0
                END
            ) AS debit_usd,

            SUM(
                CASE
                    WHEN account_currency = 'USD'
                        THEN credit_in_account_currency
                    ELSE 0
                END
            ) AS credit_usd

        FROM `tabGL Entry`

        WHERE
            party_type IN ('Supplier','Customer')
            {conditions}

        GROUP BY party_type, party
        ORDER BY party_type, party
    """, filters, as_dict=1)


# -------------------------------
# Conditions
# -------------------------------
def get_conditions(filters):

    conditions = ""

    if filters.get("from_date"):
        conditions += " AND posting_date >= %(from_date)s"

    if filters.get("to_date"):
        conditions += " AND posting_date <= %(to_date)s"

    if filters.get("company"):
        conditions += " AND company = %(company)s"

    return conditions
