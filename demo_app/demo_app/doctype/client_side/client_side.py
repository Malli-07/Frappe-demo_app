# Copyright (c) 2026, Malli and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class ClientSide(Document):
    pass

	#def validate(self):
	#	frappe.msgprint("Hello validating Event")

	#def before_save(self):
	#	frappe.msgprint("Hello before_save Event")

	#def before_insert(self):
	#	frappe.msgprint("Hello before_insert Event")

	#def after_insert(self):
	#	frappe.msgprint("Hello after_insert Event")	
	#def on_update(self):
	#	frappe.msgprint("Hello on_update Event")