import frappe
import click

def execute():
    sales_orders = frappe.get_all(
        "Sales Order",
        filters={"docstatus": 1},
        pluck="name"
    )

    for so_name in sales_orders:
        click.secho(f"Processing Sales Order: {so_name}", fg="cyan")
        so = frappe.get_doc("Sales Order", so_name)
        changed = False

        for item in so.items:
            if item.rate == 0 and item.price_list_rate > 0:
                item.rate = item.price_list_rate
                changed = True

        if changed:
            so.calculate_taxes_and_totals()
            so.save(ignore_permissions=True)
