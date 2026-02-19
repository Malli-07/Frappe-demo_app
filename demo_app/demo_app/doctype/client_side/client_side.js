// Copyright (c) 2026, Malli and contributors
// For license information, please see license.txt

frappe.ui.form.on("Client-Side", {
    refresh(frm) {
        frappe.msgprint("Hello from Client-Side Doctype!");
    },
    validate:function(frm) {
        frm.set_value('full_name', frm.doc.first_name + " " + frm.doc.middle_name + " " + frm.doc.last_name);
    }
});
