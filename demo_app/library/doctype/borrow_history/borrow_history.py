import frappe
from frappe.model.document import Document
 
class BorrowHistory(Document):
 
    def validate(self):
        self.validate_books()
 
    
    def on_workflow_action(self, action):
        if action == "Approve" and self.type == "Borrowed":
            self.borrow_books()
 
        if action == "Approve" and self.type == "Returned":
            self.return_books()
 
           
 
    def validate_books(self):
        if not self.book:
            frappe.throw("Please add at least one book")
 
        for row in self.book:
            book_doc = frappe.get_doc("Book", row.book_name)
 
            if self.type == "Borrowed" and book_doc.status == "Borrowed":
                frappe.throw(f"Book {row.book_name} is already borrowed")
 
            if self.type == "Returned" and book_doc.status == "Available":
                frappe.throw(f"Book {row.book_name} is already returned")
 
    def borrow_books(self):
        for row in self.book:
            frappe.db.set_value(
                "Book",
                row.book_name,
                "status",
                "Borrowed"
            )
 
    def return_books(self):
        for row in self.book:
            frappe.db.set_value(
                "Book",
                row.book_name,
                "status",
                "Available"
            )
 
 

 
@frappe.whitelist()
def get_available_books():
    return frappe.get_all(
        "Book",
        filters={"status": "Available"},
        pluck="name"
    )
 
 
@frappe.whitelist()
def create_borrow_request_manual(user_id, books):
    books = frappe.parse_json(books)
 
    member = frappe.db.get_value(
        "Library Member",
        {"user_id": user_id},
        "name"
    )
 
    if not member:
        frappe.throw("User not found")
 
    doc = frappe.get_doc({
        "doctype": "Borrow History",
        "type": "Borrowed",
        "workflow_state": "Pending",
        "library_member": member,
        "book": [{"book_name": b} for b in books]
    })
 
    doc.insert(ignore_permissions=True)  
    return doc.name
 
 
 
 
@frappe.whitelist()
def get_my_borrow_requests():
    library_member = frappe.db.get_value(
        "Library Member",
        {"library_user": frappe.session.user},
        "name"
    )
 
    if not library_member:
        return []
 
    requests = frappe.get_all(
        "Borrow History",
        filters={"library_member": library_member},
        fields=["name", "docstatus", "date"],
        order_by="creation desc"
    )
 
    for req in requests:
        books = frappe.get_all(
            "List Of books",
            filters={"parent": req.name},
            pluck="book_name"
        )
        req["books"] = books
 
        if req["docstatus"] == 0:
            req["status"] = "Pending Approval"
        elif req["docstatus"] == 1:
            req["status"] = "Approved"
        else:
            req["status"] = "Cancelled"
 
    return requests
 
 
@frappe.whitelist()
def validate_library_user(user_id):
    member = frappe.db.get_value(
        "Library Member",
        {"user_id": user_id},
        "name"
    )
 
    if not member:
        return {
            "valid": False,
            "message": "User ID not found in Library Member"
        }
 
    return {
        "valid": True,
        "library_member": member
    }