frappe.query_reports["TDS Summary"] = {

    filters: [

        {
            fieldname: "from_date",
            label: __("From Date"),
            fieldtype: "Date",
            default: frappe.datetime.month_start()
        },

        {
            fieldname: "to_date",
            label: __("To Date"),
            fieldtype: "Date",
            default: frappe.datetime.month_end()
        },

        {
            fieldname: "party_type",
            label: __("Party Type"),
            fieldtype: "Select",
            options: ["", "Supplier", "Customer"]
        },

        {
            fieldname: "tds_type",
            label: __("TDS Type"),
            fieldtype: "Select",
            options: ["All", "TDS", "Non-TDS"],
            default: "All"
        },

        {
            fieldname: "tds_category",
            label: __("TDS Category"),
            fieldtype: "Link",
            options: "Tax Withholding Category"
        }

    ]

};
