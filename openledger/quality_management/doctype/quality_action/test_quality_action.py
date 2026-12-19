# Copyright (c) 2018, Frappe and Contributors
# See license.txt

import frappe

from openledger.tests.utils import OpenLedgerTestSuite


class TestQualityAction(OpenLedgerTestSuite):
	def test_action_without_resolutions_is_open(self):
		action = frappe.get_doc(doctype="Quality Action", corrective_preventive="Corrective").insert()
		self.assertEqual(action.status, "Open")

		action.append("resolutions", dict(problem="Late delivery", status="Completed"))
		action.save()
		self.assertEqual(action.status, "Completed")
