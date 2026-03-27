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

        {"label": "Date", "fieldname": "date",
         "fieldtype": "Date", "width": 110},

        {"label": "Voucher Type", "fieldname": "voucher_type",
         "fieldtype": "Data", "width": 150},

        {"label": "Voucher No", "fieldname": "voucher_no",
         "fieldtype": "Dynamic Link", "options": "voucher_type", "width": 180},

        {"label": "Party Type", "fieldname": "party_type",
         "fieldtype": "Data", "width": 120},

        {"label": "Party", "fieldname": "party",
         "fieldtype": "Dynamic Link", "options": "party_type", "width": 220},

        {"label": "PAN", "fieldname": "pan",
         "fieldtype": "Data", "width": 150},

        {"label": "GSTIN", "fieldname": "gstin",
         "fieldtype": "Data", "width": 150},

        {"label": "TDS Category", "fieldname": "tds_category",
         "fieldtype": "Data", "width": 180},

        {"label": "TDS Type", "fieldname": "tds_type",
         "fieldtype": "Data", "width": 120},

        {"label": "Invoice Amount", "fieldname": "gross_amount",
         "fieldtype": "Currency", "width": 140},

        {"label": "TDS Amount", "fieldname": "tds_amount",
         "fieldtype": "Currency", "width": 140},

        {"label": "Net Amount", "fieldname": "net_amount",
         "fieldtype": "Currency", "width": 140},

    ]


def get_data(filters):

    params = {
        "from_date": filters.from_date,
        "to_date": filters.to_date
    }

    conditions = []

    if filters.get("party_type") and filters.party_type != "All":
        conditions.append("x.party_type = %(party_type)s")
        params["party_type"] = filters.party_type

    if filters.get("tds_category"):
        conditions.append("x.tds_category = %(tds_category)s")
        params["tds_category"] = filters.tds_category

    if filters.get("company") and filters.get("company") != "All":
        conditions.append("x.company = %(company)s")
        params["company"] = filters.get("company")

    where_clause = ""
    if conditions:
        where_clause = "WHERE " + " AND ".join(conditions)

    query = f"""

        SELECT * FROM (

            -- PURCHASE INVOICE

            SELECT

                pi.company AS company,
                pi.posting_date AS date,
                'Purchase Invoice' AS voucher_type,
                pi.name AS voucher_no,
                'Supplier' AS party_type,
                pi.supplier AS party,
                sup.pan,
                sup.gstin,
                sup.tax_withholding_category AS tds_category,
                pi.grand_total AS gross_amount,

                IFNULL(SUM(
                    CASE
                        WHEN gle.account = tw.account
                        THEN gle.credit - gle.debit
                        ELSE 0
                    END
                ), 0) AS tds_amount,

                CASE
                    WHEN sup.tax_withholding_category IS NOT NULL
                    THEN 'TDS'
                    ELSE 'Non-TDS'
                END AS tds_type

            FROM `tabPurchase Invoice` pi

            LEFT JOIN `tabSupplier` sup
                ON sup.name = pi.supplier

            LEFT JOIN `tabTax Withholding Account` tw
                ON tw.parent = sup.tax_withholding_category

            LEFT JOIN `tabGL Entry` gle
                ON (
                    gle.voucher_no = pi.name
                    OR gle.against_voucher = pi.name
                )
                AND gle.is_cancelled = 0

            WHERE
                pi.docstatus = 1
                AND pi.posting_date BETWEEN %(from_date)s AND %(to_date)s

            GROUP BY pi.name

            UNION ALL

            -- SALES INVOICE

            SELECT

                si.company AS company,
                si.posting_date AS date,
                'Sales Invoice' AS voucher_type,
                si.name AS voucher_no,
                'Customer' AS party_type,
                si.customer AS party,
                cust.pan,
                cust.gstin,
                cust.tax_withholding_category AS tds_category,
                si.grand_total AS gross_amount,

                IFNULL(SUM(
                    CASE
                        WHEN gle.account = tw.account
                        THEN gle.credit - gle.debit
                        ELSE 0
                    END
                ), 0) AS tds_amount,

                CASE
                    WHEN cust.tax_withholding_category IS NOT NULL
                    THEN 'TDS'
                    ELSE 'Non-TDS'
                END AS tds_type

            FROM `tabSales Invoice` si

            LEFT JOIN `tabCustomer` cust
                ON cust.name = si.customer

            LEFT JOIN `tabTax Withholding Account` tw
                ON tw.parent = cust.tax_withholding_category

            LEFT JOIN `tabGL Entry` gle
                ON (
                    gle.voucher_no = si.name
                    OR gle.against_voucher = si.name
                )
                AND gle.is_cancelled = 0

            WHERE
                si.docstatus = 1
                AND si.posting_date BETWEEN %(from_date)s AND %(to_date)s

            GROUP BY si.name

        ) x

        {where_clause}

        ORDER BY x.date DESC

    """

    rows = frappe.db.sql(query, params, as_dict=True)

    data = []

    for r in rows:

        gross = abs(r.gross_amount or 0)
        tds = abs(r.tds_amount or 0)

        if filters.get("tds_type") and filters.tds_type != "All":
            if filters.tds_type != r.tds_type:
                continue

        data.append({

            "date": r.date,
            "voucher_type": r.voucher_type,
            "voucher_no": r.voucher_no,
            "party_type": r.party_type,
            "party": r.party,
            "pan": r.pan,
            "gstin": r.gstin,
            "tds_category": r.tds_category,
            "tds_type": r.tds_type,
            "gross_amount": gross,
            "tds_amount": tds,
            "net_amount": gross - tds

        })

    return data