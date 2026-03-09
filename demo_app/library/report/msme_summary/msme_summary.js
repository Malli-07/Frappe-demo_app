// frappe.query_reports["MSME Summary"] = {
//     "filters": [
//         {
//             "fieldname": "from_date",
//             "label": "From Date",
//             "fieldtype": "Date",
//             "default": frappe.datetime.month_start()
// },
// {
//             "fieldname": "to_date",
//             "label": "To Date",
//             "fieldtype": "Date",
//             "default": frappe.datetime.get_today()
// },
//         {
//             "fieldname": "company",
//             "label": "Company",
//             "fieldtype": "Select",
//             "options": "All",
//             "default": "All"
//         },
//         {
//             "fieldname": "msme_type",
//             "label": "MSME Type",
//             "fieldtype": "Select",
//             "options": "\nAll\nMSME\nNon MSME",
//             "default": "All"
//         },
//         {
//             "fieldname": "period",
//             "label": "Period",
//             "fieldtype": "Select",
//             "options": "\nAll\nBefore 45 Days\nAfter 45 Days",
//             "default": "All"
//         }
//     ],
//     onload: function(report) {

//         frappe.db.get_list("Company", {
//             fields: ["name"],
//             limit: 100
//         }).then((companies) => {

//             let opts = "All\n";

//             companies.forEach(c => {
//                 opts += c.name + "\n";
//             });

//             let filter = report.get_filter("company");
//             filter.df.options = opts;
//             filter.refresh();
//         });

//     }

// };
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
            "fieldtype": "Select",
            "options": "All",
            "default": "All",
            "on_change": function () {
                frappe.query_report.refresh();
            }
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

            // only set default if empty
            if (!filter.get_value()) {
                filter.set_value("All");
            }

        });

    }
};