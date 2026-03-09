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
        },
        {
            fieldname: "company",
            label: __("Company"),
            fieldtype: "Select",
            options: ["All"],
            default: "All",
            on_change: function() { frappe.query_report.refresh(); }
        }
    ],

    onload: function (report) {
        // Fetch companies dynamically and add to dropdown
        frappe.call({
            method: "frappe.client.get_list",
            args: {
                doctype: "Company",
                fields: ["name"],
                limit_page_length: 100
            },
            callback: function (r) {
                if (r.message) {
                    let company_filter = report.get_filter("company");
                    let options = ["All"];

                    r.message.forEach(c => {
                        options.push(c.name);
                    });

                    company_filter.df.options = options;
                    company_filter.refresh();
                     // only set default if empty
            if (!filter.get_value()) {
                filter.set_value("All");
            }
                }
            }
        });
    }
};
