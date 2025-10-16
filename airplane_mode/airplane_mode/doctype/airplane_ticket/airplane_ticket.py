# Copyright (c) 2025, Prashant Kamble and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

from airplane_mode.patches.populate_seats import generate_unique_seat


class AirplaneTicket(Document):
	def validate(self):
		validate_duplicate_add_ons(self.add_ons)
		validate_seat_capacity(self)
		self.total_amount = calculate_total_flight_price(self.flight_price, self.add_ons)

	def on_submit(self):
		if self.status != "Boarded":
			frappe.throw("Cannot submit ticket. Status must be 'Boarded' to submit the ticket.")

	def before_insert(self):
		self.seat = generate_unique_seat(self)


def validate_duplicate_add_ons(add_ons):
	seen = set()
	duplicates = []
	for d in add_ons:
		if d.item in seen:
			duplicates.append(d)
		else:
			seen.add(d.item)
	if duplicates:
		last_duplicate = duplicates[-1]
		add_ons.remove(last_duplicate)
		frappe.msgprint("Duplicate Add-ons found. The last duplicate entry has been removed.")


def calculate_total_flight_price(flight_price, add_ons):
	total_amount = 0
	if add_ons:
		for row in add_ons:
			if row.amount:
				total_amount += row.amount
	total = float(flight_price) + float(total_amount)
	return total


def validate_seat_capacity(doc):
	airplane_flight = frappe.get_value("Airplane Flight", doc.flight, "airplane")
	airplane_capacity = frappe.get_value("Airplane", airplane_flight, "capacity")
	ticket_count = frappe.db.count("Airplane Ticket", {"flight": doc.flight})
	if int(airplane_capacity) <= int(ticket_count):
		frappe.throw("Cannot book ticket. flight capacity is full.")
