import frappe

from openledger.regional.report.electronic_invoice_register.electronic_invoice_register import execute
from openledger.tests.utils import OpenLedgerTestSuite


class TestElectronicInvoiceRegister(OpenLedgerTestSuite):
	def test_company_is_required(self):
		filters = frappe._dict(from_date="2026-01-01", to_date="2026-12-31")
		self.assertRaises(frappe.ValidationError, execute, filters)

		execute(frappe._dict(filters, company="_Test Company"))
