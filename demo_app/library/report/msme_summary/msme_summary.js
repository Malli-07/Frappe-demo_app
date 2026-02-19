frappe.query_reports["MSME Summary"] = {
    "filters": [
        {
            "fieldname": "from_date",
            "label": "From Date",
            "fieldtype": "Date"
        },
        {
            "fieldname": "to_date",
            "label": "To Date",
            "fieldtype": "Date"
        },
        {
            "fieldname": "company",
            "label": "Company",
            "fieldtype": "Select",
            "options": "\nAll\nUnit-1\nUnit-2\nUnit-3",
            "default": "All"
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
