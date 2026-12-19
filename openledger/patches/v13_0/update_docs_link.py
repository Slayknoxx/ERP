# Copyright (c) 2023, Frappe Technologies Pvt. Ltd. and Contributors
# License: MIT. See LICENSE


import frappe


def execute():
	navbar_settings = frappe.get_single("Navbar Settings")
	for item in navbar_settings.help_dropdown:
		if item.is_standard and item.route == "https://github.com/Slayknoxx/ERP":
			item.route = "https://github.com/Slayknoxx/ERP"

	navbar_settings.save()
