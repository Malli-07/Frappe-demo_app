import frappe

def validate_purchase_order(doc, method):
    frappe.logger().info(" Purchase Order hook executed")

    if doc.grand_total < 1000:
        frappe.throw("Purchase Order total must be at least 1000")