# Copyright (c) 2025, Prashant Kamble and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class FlightPassenger(Document):
	def validate(self):
		first = self.first_name or ""
		last = self.last_name or ""

		first = first.strip()
		last = last.strip()

		if first and last:
			self.full_name = f"{first} {last}"
		else:
			self.full_name = first or last

	def save(self, *args, **kwargs):
		super().save(*args, **kwargs)
		if self.last_name == "":
			frappe.throw("Last Name is mandatory")
