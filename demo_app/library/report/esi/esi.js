frappe.query_reports["ESI"] = {
    filters: [
        {
            fieldname: "company",
            label: __("Company"),
            fieldtype: "Select",
            options: "All",
            default: "All",
            
        },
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
        }
    ],

    onload: function (report) {

        frappe.db.get_list("Company", {
            fields: ["name"],
            limit: 100
        }).then((companies) => {

            let opts = ["All"];

            companies.forEach(c => {
                opts.push(c.name);
            });

            let filter = report.get_filter("company");

            filter.df.options = opts.join("\n");
            filter.refresh();

            

        });

    }
};