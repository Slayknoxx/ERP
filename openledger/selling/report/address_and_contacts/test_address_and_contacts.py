# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and Contributors
# See license.txt

import frappe

from openledger.crm.doctype.lead.test_lead import make_lead
from openledger.selling.report.address_and_contacts.address_and_contacts import execute
from openledger.tests.utils import OpenLedgerTestSuite


class TestAddressAndContacts(OpenLedgerTestSuite):
	def test_lead_uses_its_own_name_field(self):
		# Lead has no `partner_name`; the report must query `lead_name` instead of erroring out.
		lead = make_lead()

		_columns, data = execute(frappe._dict({"party_type": "Lead", "party_name": lead.name}))

		self.assertTrue(any(row[0] == lead.name for row in data))
