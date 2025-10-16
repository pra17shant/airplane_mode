// Copyright (c) 2025, Prashant Kamble and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airplane Ticket", {
	refresh(frm) {
		frm.add_custom_button(
			__("Assign Seat"),
			function () {
				assign_seat(frm);
			},
			__("Actions")
		);
	},
});

function assign_seat(frm) {
	let d = new frappe.ui.Dialog({
		title: "Assign Seat",
		fields: [
			{
				label: "Seat Number",
				fieldname: "set_number",
				fieldtype: "Data",
			},
		],
		size: "small",
		primary_action_label: "Save",
		primary_action(values) {
			frm.set_value("seat", values.set_number);
			frm.save();
			d.hide();
		},
	});
	d.show();
}
