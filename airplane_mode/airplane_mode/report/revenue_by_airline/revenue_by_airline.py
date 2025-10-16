# Copyright (c) 2025, Prashant Kamble and contributors
# For license information, please see license.txt

import frappe
from frappe.query_builder import DocType
from frappe.query_builder.functions import Sum


def execute(filters=None):
	airlines = frappe.get_all("Airline", pluck="name")

	AirplaneTicket = DocType("Airplane Ticket")
	AirplaneFlight = DocType("Airplane Flight")
	Airplane = DocType("Airplane")

	total_revenue = 0
	data = []

	for airline in airlines:
		q = (
			frappe.qb.from_(AirplaneTicket)
			.inner_join(AirplaneFlight)
			.on(AirplaneTicket.flight == AirplaneFlight.name)
			.inner_join(Airplane)
			.on(AirplaneFlight.airplane == Airplane.name)
			.select(Sum(AirplaneTicket.total_amount))
			.where(AirplaneTicket.docstatus == 1)
			.where(Airplane.airline == airline)
		)
		revenue = q.run()[0][0] or 0
		total_revenue += revenue
		data.append({"airline": airline, "revenue": revenue})

	columns = [
		{"label": "Airline", "fieldname": "airline", "fieldtype": "Link", "options": "Airline", "width": 200},
		{"label": "Revenue", "fieldname": "revenue", "fieldtype": "Currency", "width": 150},
	]

	summary = [{"label": "Total Revenue", "value": total_revenue, "indicator": "Green"}]

	chart = {
		"data": {
			"labels": [d["airline"] for d in data],
			"datasets": [{"name": "Revenue", "values": [d["revenue"] for d in data]}],
		},
		"type": "donut",
	}

	data.append({"airline": "Total", "revenue": total_revenue})

	return columns, data, None, chart, summary
