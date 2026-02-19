#import frappe

#def validate_purchase_order(doc, method):
    #frappe.logger().info(" Purchase Order hook executed")
    
    #if doc.grand_total < 1000:
        #frappe.throw("Purchase Order total must be at least 1000") 

#import frappe

#def validate_purchase_order(doc, method):
 #   frappe.logger().info("Purchase Order validation started")

    
  #  if doc.grand_total < 1000:
   #     frappe.throw("Purchase Order total must be at least 1000")
#
    # Fetch supplier country
#   supplier_country = frappe.db.get_value(
 #       "Supplier",
  #      doc.supplier,
   #     "country"
   # )

   
   


import frappe

def validate_purchase_order(doc, method):
    frappe.logger().info("Purchase Order hook executed")
    if doc.grand_total < 1000:
        frappe.throw("Purchase Order total  must be atleast 1000")
    if not doc.required_date:
        frappe.throw("Required Date is mandatory for Purchase Order")
