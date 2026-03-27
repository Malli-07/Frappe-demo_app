import frappe


def execute(filters=None):
    filters = filters or {}

    columns = get_columns()
    data = get_data(filters)

    return columns, data


def get_columns():
    return [
        {"label": "Date", "fieldname": "date", "fieldtype": "Date", "width": 110},
        
        {"label": "Amount Of Payment", "fieldname": "amount_of_payment", "fieldtype": "Currency", "width": 150},
        
        {"label": "Nature Of Payment", "fieldname": "nature_of_payment", "fieldtype": "Data", "width": 160},
        
        {"label": "Name of Payee", "fieldname": "name_of_payee", "fieldtype": "Data", "width": 150},
        
		{"label": "Pan Of Payee(Optional)", "fieldname": "pan_of_payee", "fieldtype": "Data", "width": 150},
        
		{"label": "Address Line 1", "fieldname": "address_line_1", "fieldtype": "Data", "width": 150},
        
		{"label": "Address Line 2", "fieldname": "address_line_2", "fieldtype": "Data", "width": 150},
        
		{"label": "City or Town or District", "fieldname": "city_or_town_or_district", "fieldtype": "Data", "width": 150},
        
		{"label": "Pin Code", "fieldname": "pin_code", "fieldtype": "Data", "width": 120},
        
		{"label": "Description", "fieldname": "description", "fieldtype": "Data", "width": 200},
    ]


def get_data(filters):

    conditions = []
    values = {}

    
    if filters.get("from_date"):
        conditions.append("gle.posting_date >= %(from_date)s")
        values["from_date"] = filters.get("from_date")

    if filters.get("to_date"):
        conditions.append("gle.posting_date <= %(to_date)s")
        values["to_date"] = filters.get("to_date")

    # if filters.get("company"):
    #     conditions.append("gle.company = %(company)s")
    #     values["company"] = filters.get("company")
    if filters.get("company") and filters.get("company") != "All":
        conditions.append("gle.company = %(company)s")
        values["company"] = filters.get("company")
    

    condition_query = ""
    if conditions:
        condition_query = " AND " + " AND ".join(conditions)

    query = f"""
        SELECT
            gle.posting_date AS date,
            gle.debit AS amount_of_payment,
            gle.account AS nature_of_payment,
            sup.supplier_name AS name_of_payee,
            sup.pan AS pan_of_payee,
            gle.remarks AS description,
            NULL AS address_line_1,
            NULL AS address_line_2,
            NULL AS city_or_town_or_district,
            NULL AS pin_code

        FROM `tabGL Entry` gle

        LEFT JOIN `tabSupplier` sup
            ON gle.party = sup.name

        WHERE gle.docstatus = 1
        AND gle.party_type = 'Supplier'
        AND gle.debit > 0
        AND gle.account NOT LIKE '%%TDS%%'
        {condition_query}

        ORDER BY gle.posting_date
    """

    return frappe.db.sql(query, values, as_dict=1)


@frappe.whitelist()
@frappe.validate_and_sanitize_search_inputs
def get_companies(doctype, txt, searchfield, start, page_len, filters):

    companies = frappe.db.sql("""
        SELECT name
        FROM `tabCompany`
        WHERE name LIKE %(txt)s
        ORDER BY name
        LIMIT %(start)s, %(page_len)s
    """, {
        "txt": "%" + txt + "%",
        "start": start,
        "page_len": page_len
    })

    companies = [["All"]] + companies

    return companies
