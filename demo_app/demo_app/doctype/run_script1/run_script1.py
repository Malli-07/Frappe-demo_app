# Copyright (c) 2026, Malli and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Run_Script1(Document):
	pass
import frappe
from frappe.model.document import Document




@frappe.whitelist()
class RunScript1(Document):
    frappe.msgprint("Hello from RunScript1")

