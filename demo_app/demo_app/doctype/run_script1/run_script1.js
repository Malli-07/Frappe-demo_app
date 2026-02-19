// Copyright (c) 2026, Malli and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Run_Script1", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on('Run Script1', {
    refresh(frm) {
        frm.add_custom_button('Run', () => {
            frappe.call({
                method: 'demo_app.demo_app.doctype.run_script1.run_script1.execute_python_script',
                callback(r) {
                    if (r.message) {
                        frappe.msgprint({
                            title: 'Output',
                            message: r.message.message,
                            indicator: 'green'
                        });

                        frm.set_value('output', r.message.message);
                    }
                }
            });
        }).addClass('btn-primary');
    }
});
