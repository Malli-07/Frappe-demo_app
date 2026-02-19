import frappe
from frappe.model.document import Document


class LibraryMember(Document):
    pass

    # def before_save(self):

    #     # 1️⃣ Auto full name
    #     self.full_name = f"{self.first_name} {self.last_name or ''}".strip()

        # # 2️⃣ Get previously borrowed books (from DB)
        # old_books = set()
        # if not self.is_new():
        #     old_rows = frappe.get_all(
        #         "List Of books",
        #         filters={
        #             "parent": self.name,
        #             "parenttype": "Library Member"
        #         },
        #         pluck="book_name"
        #     )
        #     old_books = set(old_rows)

        # # 3️⃣ Get currently selected books (from form)
        # current_books = set(
        #     row.book_name for row in self.book_name if row.book_name
        # )

        # # 4️⃣ BORROW LOGIC (newly added books)
        # for book in current_books:
        #     book_doc = frappe.get_doc("Book", book)

        #     if book_doc.status == "Borrowed" and book_doc.borrowed_by != self.name:
        #         frappe.throw(f"The book '{book_doc.book_name}' is already borrowed")

        #     if book_doc.status == "Available":
        #         book_doc.status = "Borrowed"
        #         book_doc.borrowed_by = self.name
        #         book_doc.save(ignore_permissions=True)

        # # 5️⃣ RETURN LOGIC (removed books)
        # returned_books = old_books - current_books

        # for book in returned_books:
        #     book_doc = frappe.get_doc("Book", book)

        #     if book_doc.borrowed_by == self.name:
        #         book_doc.status = "Available"
        #         book_doc.borrowed_by = None
        #         book_doc.save(ignore_permissions=True)
# @frappe.whitelist()
# def return_book(member, book, row_name):

#     book_doc = frappe.get_doc("Book", book)

#     # 🔐 Allow return if book is borrowed by this member
#     # or borrowed_by is empty (legacy/bad data)
#     if book_doc.borrowed_by and book_doc.borrowed_by != member:
#         frappe.throw("This book was not borrowed by this member.")

#     # ✅ RETURN
#     book_doc.status = "Available"
#     book_doc.borrowed_by = None
#     book_doc.save(ignore_permissions=True)

#     frappe.db.set_value(
#         "List Of books",
#         row_name,
#         "return_date",
#         frappe.utils.nowdate()
#     )




