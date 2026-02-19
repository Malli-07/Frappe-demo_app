frappe.pages['demopage'].on_page_load = function(wrapper) {
	var page = frappe.ui.make_app_page({
		parent: wrapper,
		title: 'Demo Page',
		single_column: true
	});
	page.body.on('click', '#popup-btn', function () {
        frappe.msgprint("SPL ... Strategtic Planning & Lean ");
    });

	$(frappe.render_template("demopage", {})).appendTo(page.body);
};