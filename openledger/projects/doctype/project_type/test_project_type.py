# Copyright (c) 2017, Frappe Technologies Pvt. Ltd. and Contributors
# See license.txt

import frappe

from openledger.selling.doctype.sales_order.mapper import make_project
from openledger.selling.doctype.sales_order.test_sales_order import make_sales_order
from openledger.tests.utils import OpenLedgerTestSuite


class TestProjectType(OpenLedgerTestSuite):
	def test_project_from_sales_order_without_external_project_type(self):
		frappe.db.delete("Project Type", "External")
		project = make_project(make_sales_order().name)
		project.insert()
		self.assertFalse(project.project_type)
