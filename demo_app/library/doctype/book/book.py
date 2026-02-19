# Copyright (c) 2026, Malli and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Book(Document):

    def validate(self):
        # BORROW LOGIC
        if self.status == "Borrowed":

            if not self.borrowed_by:
                frappe.throw("Please select Library User")

            old_status = frappe.db.get_value(
                "Book", self.name, "status"
            )

            if old_status == "Borrowed":
                frappe.throw("This book is already borrowed")

        # RETURN LOGIC
        if self.status == "Available":

            old_status = frappe.db.get_value(
                "Book", self.name, "status"
            )

            if old_status == "Available":
                self.borrowed_by = None
				


	
