# Copyright (c) 2026, Malli
# For license information, please see license.txt

import frappe



def execute(filters=None):

    filters = frappe._dict(filters or {})

    if not filters.get("from_date") or not filters.get("to_date"):
        frappe.throw("From Date and To Date are required")

    columns = get_columns()
    data = get_data(filters)

    return columns, data




def get_columns():

    return [

        {
            "label": "Invoice Date",
            "fieldname": "invoice_date",
            "fieldtype": "Date",
            "width": 110
        },

        {
            "label": "Invoice No",
            "fieldname": "invoice_no",
            "fieldtype": "Dynamic Link",
            "options": "voucher_type",
            "width": 180
        },

        {
            "label": "Voucher Type",
            "fieldname": "voucher_type",
            "fieldtype": "Data",
            "hidden": 1
        },

        {
            "label": "Party Name",
            "fieldname": "party_name",
            "fieldtype": "Data",
            "width": 220
        },

        {
            "label": "GSTIN",
            "fieldname": "gstin",
            "fieldtype": "Data",
            "width": 150
        },

        {
            "label": "Amount",
            "fieldname": "invoice_amount",
            "fieldtype": "Currency",
            "width": 140
        },

     
        {
            "label": "MSME No",
            "fieldname": "msme_no",
            "fieldtype": "Dynamic Link",
            "options": "supplier",
            "width": 180
        },

        
        {
            "label": "Supplier",
            "fieldname": "supplier",
            "fieldtype": "Link",
            "options": "Supplier",
            "hidden": 1
        },

        {
            "label": "MSME Category",
            "fieldname": "major_msme_activity",
            "fieldtype": "Data",
            "width": 150
        },

        {
            "label": "Size",
            "fieldname": "msme_size",
            "fieldtype": "Data",
            "width": 100
        }

    ]

def get_data(filters):

    params = {
        "from_date": filters.get("from_date"),
        "to_date": filters.get("to_date"),
    }

    conditions = ""


    
    if filters.get("company") and filters.get("company") != "All":

        conditions += " AND gle.company = %(company)s"
        params["company"] = filters.get("company")

    


  
    if filters.get("msme_type") == "MSME":

        conditions += " AND s.msme_no IS NOT NULL AND s.msme_no != ''"


    elif filters.get("msme_type") == "Non MSME":

        conditions += " AND (s.msme_no IS NULL OR s.msme_no = '')"


    
    if filters.get("period") == "Before 45 Days":

        conditions += " AND DATEDIFF(CURDATE(), gle.posting_date) > 45"


    elif filters.get("period") == "After 45 Days":

        conditions += " AND DATEDIFF(CURDATE(), gle.posting_date) <= 45"



    query = f"""

        SELECT

            gle.posting_date AS invoice_date,

            gle.voucher_no AS invoice_no,

            gle.voucher_type AS voucher_type,

            s.supplier_name AS party_name,

            s.gstin AS gstin,

            gle.credit AS invoice_amount,

            s.msme_no AS msme_no,
            

            s.name AS supplier,


            CASE

                WHEN s.msme_no IS NOT NULL AND s.msme_no != '' THEN 'MSME'

                ELSE 'Non MSME'

            END AS major_msme_activity,


            s.msme_size AS msme_size


        FROM `tabGL Entry` gle

        INNER JOIN `tabSupplier` s
        ON gle.party = s.name


        WHERE

            gle.party_type = 'Supplier'

            AND gle.docstatus = 1

            AND gle.posting_date BETWEEN %(from_date)s AND %(to_date)s

            {conditions}


        ORDER BY gle.posting_date ASC

    """


    data = frappe.db.sql(query, params, as_dict=True)

    return data
