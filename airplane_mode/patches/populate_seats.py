import random
import string

import frappe


def execute():
	existing_seats = frappe.get_all("Airplane Ticket", fields=["name", "seat"])
	for i in existing_seats:
		if i.get("seat") is None or i.get("seat") == "":
			doc = frappe.get_doc("Airplane Ticket", i.name)
			doc.seat = generate_unique_seat()
			doc.save()


def generate_unique_seat(flight=None):
	if flight:
		existing_seats = frappe.get_all("Airplane Ticket", filters={"flight": flight}, pluck="seat")
	else:
		existing_seats = frappe.get_all("Airplane Ticket", pluck="seat")
	existing_seats = set(existing_seats)

	for _ in range(100):
		seat_number = random.randint(1, 99)
		seat_letter = random.choice(string.ascii_uppercase[:5])
		seat = f"{seat_number}{seat_letter}"
		if seat not in existing_seats:
			return seat
	frappe.throw("Unable to assign unique seat number. All seats may be occupied.")
