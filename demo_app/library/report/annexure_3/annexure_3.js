frappe.query_reports["Annexure 3"] = {
    filters: [
        {
            fieldname: "from_date",
            label: __("From Date"),
            fieldtype: "Date",
            reqd: 1
        },
        {
            fieldname: "to_date",
            label: __("To Date"),
            fieldtype: "Date",
            reqd: 1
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
            if (!company_filter.get_value()) {
                company_filter.set_value("All");
            }
                }
            }
        });
    }
};