// Copyright (c) 2026, Malli and contributors
// For license information, please see license.txt

frappe.query_reports["USD Summary Report"] = {
	"filters": [
		{
			"field": "from_date",
			"label": __("From Date"),
			"fieldtype": "Date",
			"reqd": 1,
			"default": frappe.datetime.month_start()
		},
		{
			"fieldname": "to_date",
			"label": __("To Date"),
			"fieldtype": "Date",
			"reqd": 1,
			"default": frappe.datetime.month_end()
		},
		{
    		"fieldname": "company",
    		"label": __("Company"),
    		"fieldtype": "Select",
    		"options": "All",
			"default":"All",
    		"reqd": 1,
			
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
            
                }
            }
		
        });
	}
};
