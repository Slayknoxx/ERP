import frappe

import openledger
from openledger.tests.utils import OpenLedgerTestSuite


@openledger.allow_regional
def test_method():
	return "original"


class TestInit(OpenLedgerTestSuite):
	def test_regional_overrides(self):
		frappe.flags.country = "Maldives"
		self.assertEqual(test_method(), "original")
