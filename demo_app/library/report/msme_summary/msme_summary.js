frappe.query_reports["MSME Summary"] = {
    "filters": [
        {
            "fieldname": "from_date",
            "label": "From Date",
            "fieldtype": "Date",
            "default": frappe.datetime.month_start()
},
{
            "fieldname": "to_date",
            "label": "To Date",
            "fieldtype": "Date",
            "default": frappe.datetime.get_today()
},
        {
            "fieldname": "company",
            "label": "Company",
            "fieldtype": "Link",
            "options": "Company",
            "default": ""
        },
        {
            "fieldname": "msme_type",
            "label": "MSME Type",
            "fieldtype": "Select",
            "options": "\nAll\nMSME\nNon MSME",
            "default": "All"
        },
        {
            "fieldname": "period",
            "label": "Period",
            "fieldtype": "Select",
            "options": "\nAll\nBefore 45 Days\nAfter 45 Days",
            "default": "All"
        }
    ]
};
