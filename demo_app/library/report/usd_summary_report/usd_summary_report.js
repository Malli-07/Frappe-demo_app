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
    		"fieldtype": "Link",
    		"options": "Company",
    		"reqd": 1
}


	]
};
