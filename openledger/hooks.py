app_name = "openledger"
app_title = "OpenLedger"
app_publisher = "OpenLedger ERP Contributors"
app_description = """Open source ERP made simple"""
app_icon = "fa fa-th"
app_color = "#0f766e"
app_email = "129563891+Slayknoxx@users.noreply.github.com"
app_license = "GNU General Public License (v3)"
source_link = "https://github.com/Slayknoxx/ERP"
app_logo_url = "/assets/openledger/images/openledger-logo.svg"
app_home = "/desk/home"

add_to_apps_screen = [
	{
		"name": app_name,
		"logo": "/assets/openledger/images/openledger-logo.svg",
		"title": app_title,
		"route": app_home,
		"setup_wizard_text": "Let's give your business a home.",
		"has_permission": "openledger.check_app_permission",
		"sequence_id": 1,
	}
]

# Modules that are only accessible via code and not via the UI. These modules are not shown in the sidebar or in the modules list.
code_only_modules = {
	# Integrations and Utilities are a handful of settings and tools each, so they sit in the Setup
	# sidebar with the rest of the configuration rather than taking two places in the dock.
	"OpenLedger Integrations": ["Setup"],
	"Utilities": ["Setup"],
	"Telephony": ["Setup"],
	# Its one doctype, Communication Medium, describes how a call reaches someone, so it sits in
	# the Integrations section beside the call settings rather than in a shell of its own.
	"Communication": ["Setup"],
	"EDI": ["Setup"],
	"Bulk Transaction": ["Setup"],
	# Subcontracting is sending work out to be manufactured, so its orders and receipts live in the
	# Manufacturing sidebar.
	"Subcontracting": ["Manufacturing"],
	# Its records are country-specific tax settings and returns, so they sit with the rest of the
	# tax setup and reports in Accounts.
	"Regional": ["Accounts"],
	# Maintenance schedules and visits are after-sales upkeep of what was sold, so they live in a
	# Maintenance section of the Quality sidebar.
	"Maintenance": ["Quality Management"],
}

develop_version = "17.x.x-develop"

app_include_js = "openledger.bundle.js"
app_include_css = "openledger.bundle.css"
web_include_css = "openledger-web.bundle.css"
email_css = "email_openledger.bundle.css"

app_include_icons = [
	"/assets/openledger/icons/pos-icons.svg",
	"/assets/openledger/icons/module-icons.svg",
]

web_include_icons = [
	"/assets/openledger/icons/pos-icons.svg",
]

doctype_js = {
	"Address": "public/js/address.js",
	"Customer": [
		"public/js/party_overview.js",
		"public/js/customer_overview.js",
		"public/js/party_items.js",
	],
	"Supplier": [
		"public/js/party_overview.js",
		"public/js/supplier_overview.js",
		"public/js/party_items.js",
	],
	"Sales Order": "public/js/sales_order_proforma.js",
	"Communication": "public/js/communication.js",
	"Event": "public/js/event.js",
	"Newsletter": "public/js/newsletter.js",
	"Contact": "public/js/contact.js",
}
doctype_list_js = {
	"Code List": [
		"edi/doctype/code_list/code_list_import.js",
	],
	"Common Code": [
		"edi/doctype/code_list/code_list_import.js",
	],
}

page_js = {"print": "public/js/print.js"}

extend_doctype_class = {"Address": "openledger.accounts.custom.address.OpenLedgerAddress"}

# deny Website Users on whitelisted methods without `allow_website_user` or `allow_guest`
enforce_website_user_check = True

override_whitelisted_methods = {
	"frappe.www.contact.send_message": "openledger.templates.utils.send_message",
	"openledger.accounts.doctype.accounting_dimension.accounting_dimension.get_dimensions": "openledger.accounts.doctype.accounting_dimension.accounting_dimension.get_dimensions_for_user",
}

welcome_email = "openledger.setup.utils.welcome_email"

# setup wizard
setup_wizard_requires = "assets/openledger/js/setup_wizard.js"
setup_wizard_stages = "openledger.setup.setup_wizard.setup_wizard.get_setup_stages"

before_install = "openledger.setup.utils.validate_payments_compatibility"
after_install = "openledger.setup.install.after_install"

after_app_install = "openledger.setup.install.after_app_install"
after_app_uninstall = "openledger.setup.install.after_app_uninstall"

# tests still use emails as user IDs
email_as_user_id_in_tests = True

after_migrate = "openledger.setup.doctype.territory.territory.restrict_customer_territory_permissions"

before_migrate = "openledger.setup.utils.validate_payments_compatibility"

# patches that must stop the migration when they fail, even with `bench migrate --skip-failing`
never_skip_patches = [
	"openledger.patches.v16_0.update_serial_batch_entries",
	"openledger.patches.v16_0.move_sub_assembly_rate_setting_to_bom_item",
]

boot_session = "openledger.startup.boot.boot_session"
notification_config = "openledger.startup.notifications.get_notification_config"
filters_config = "openledger.startup.filters.get_filters_config"
additional_print_settings = "openledger.controllers.print_settings.get_print_settings"

on_session_creation = "openledger.portal.utils.create_customer_or_supplier"

treeviews = [
	"Account",
	"Cost Center",
	"Warehouse",
	"Item Group",
	"Customer Group",
	"Supplier Group",
	"Sales Person",
	"Territory",
	"Department",
]

demo_master_doctypes = [
	"item_group",
	"item",
	"customer_group",
	"supplier_group",
	"customer",
	"supplier",
]

jinja = {
	"methods": [
		"openledger.stock.serial_batch_bundle.get_serial_or_batch_nos",
	],
}

# website
webform_list_context = "openledger.controllers.website_list_for_contact.get_webform_list_context"

calendars = ["Task", "Work Order", "Sales Order", "Holiday List", "ToDo"]

website_generators = ["BOM", "Sales Partner"]

website_context = {
	"favicon": "/assets/openledger/images/openledger-favicon.svg",
	"splash_image": "/assets/openledger/images/openledger-logo.svg",
}

# nosemgrep
website_route_rules = [
	{
		"from_route": "/rfq/<path:name>",
		"to_route": "rfq",
		"defaults": {
			"doctype": "Request for Quotation",
			"parents": [{"label": "Request for Quotation", "route": "rfq"}],
		},
	},
	{"from_route": "/banking/<path:app_path>", "to_route": "banking"},
]

standard_navbar_items = [
	{
		"item_label": "Delete Demo Data",
		"item_type": "Action",
		"action": "openledger.demo.clear_demo();",
		"is_standard": 1,
		"condition": "eval: frappe.boot.sysdefaults.demo_company && frappe.boot.sysdefaults.demo_company.length > 0",
		"icon": "trash",
	},
]

sounds = [
	{"name": "incoming-call", "src": "/assets/openledger/sounds/incoming-call.mp3", "volume": 0.2},
	{"name": "call-disconnect", "src": "/assets/openledger/sounds/call-disconnect.mp3", "volume": 0.2},
	{"name": "numpad-touch", "src": "/assets/openledger/sounds/numpad-touch.mp3", "volume": 0.8},
]

permission_query_conditions = {
	"Employee": "openledger.setup.doctype.employee.employee.get_permission_query_conditions",
	"Asset Activity": "openledger.assets.doctype.asset_activity.asset_activity.get_permission_query_conditions",
	"Contract": "openledger.crm.doctype.contract.contract.get_permission_query_conditions",
	"Item": "openledger.stock.doctype.company_restriction.company_restriction.get_permission_query_conditions",
	"Customer": "openledger.stock.doctype.company_restriction.company_restriction.get_permission_query_conditions",
	"Supplier": "openledger.stock.doctype.company_restriction.company_restriction.get_permission_query_conditions",
	"Voice Call Settings": "openledger.telephony.doctype.voice_call_settings.voice_call_settings.get_permission_query_conditions",
	"Call Log": "openledger.telephony.doctype.call_log.call_log.get_permission_query_conditions",
	"Activity Cost": "openledger.controllers.linked_company_permission.get_permission_query_conditions",
	"Asset Maintenance Log": "openledger.controllers.linked_company_permission.get_permission_query_conditions",
	"Asset Shift Allocation": "openledger.controllers.linked_company_permission.get_permission_query_conditions",
	"Bank Guarantee": "openledger.controllers.linked_company_permission.get_permission_query_conditions",
	"Delivery Schedule Item": "openledger.controllers.linked_company_permission.get_permission_query_conditions",
	"Packing Slip": "openledger.controllers.linked_company_permission.get_permission_query_conditions",
	"Process Payment Reconciliation Log": "openledger.controllers.linked_company_permission.get_permission_query_conditions",
	"Process Period Closing Voucher": "openledger.controllers.linked_company_permission.get_permission_query_conditions",
	"Process Subscription": "openledger.controllers.linked_company_permission.get_permission_query_conditions",
	"Project Update": "openledger.controllers.linked_company_permission.get_permission_query_conditions",
	"*": "openledger.stock.doctype.company_restriction.company_restriction.get_inherited_permission_query_conditions",
}

has_permission = {
	"Employee": "openledger.setup.doctype.employee.employee.has_permission",
	"Asset Activity": "openledger.assets.doctype.asset_activity.asset_activity.has_permission",
	"Contract": "openledger.crm.doctype.contract.contract.has_permission",
	"Item": "openledger.stock.doctype.company_restriction.company_restriction.has_permission",
	"Customer": "openledger.stock.doctype.company_restriction.company_restriction.has_permission",
	"Supplier": "openledger.stock.doctype.company_restriction.company_restriction.has_permission",
	"Voice Call Settings": "openledger.telephony.doctype.voice_call_settings.voice_call_settings.has_permission",
	"Call Log": "openledger.telephony.doctype.call_log.call_log.has_permission",
	"Activity Cost": "openledger.controllers.linked_company_permission.has_permission",
	"Asset Maintenance Log": "openledger.controllers.linked_company_permission.has_permission",
	"Asset Shift Allocation": "openledger.controllers.linked_company_permission.has_permission",
	"Bank Guarantee": "openledger.controllers.linked_company_permission.has_permission",
	"Delivery Schedule Item": "openledger.controllers.linked_company_permission.has_permission",
	"Packing Slip": "openledger.controllers.linked_company_permission.has_permission",
	"Process Payment Reconciliation Log": "openledger.controllers.linked_company_permission.has_permission",
	"Process Period Closing Voucher": "openledger.controllers.linked_company_permission.has_permission",
	"Process Subscription": "openledger.controllers.linked_company_permission.has_permission",
	"Project Update": "openledger.controllers.linked_company_permission.has_permission",
	"*": "openledger.stock.doctype.company_restriction.company_restriction.has_inherited_permission",
}

has_website_permission = {
	"Sales Order": "openledger.controllers.website_list_for_contact.has_website_permission",
	"Quotation": "openledger.controllers.website_list_for_contact.has_website_permission",
	"Sales Invoice": "openledger.controllers.website_list_for_contact.has_website_permission",
	"Supplier Quotation": "openledger.controllers.website_list_for_contact.has_website_permission",
	"Purchase Order": "openledger.controllers.website_list_for_contact.has_website_permission",
	"Purchase Invoice": "openledger.controllers.website_list_for_contact.has_website_permission",
	"Material Request": "openledger.controllers.website_list_for_contact.has_website_permission",
	"Delivery Note": "openledger.controllers.website_list_for_contact.has_website_permission",
	"Issue": "openledger.support.doctype.issue.issue.has_website_permission",
	"Timesheet": "openledger.controllers.website_list_for_contact.has_website_permission",
}


period_closing_doctypes = [
	"Sales Invoice",
	"Purchase Invoice",
	"Journal Entry",
	"Bank Clearance",
	"Stock Entry",
	"Dunning",
	"Invoice Discounting",
	"Payment Entry",
	"Period Closing Voucher",
	"Process Deferred Accounting",
	"Asset",
	"Asset Capitalization",
	"Asset Repair",
	"Delivery Note",
	"Landed Cost Voucher",
	"Purchase Receipt",
	"Stock Reconciliation",
	"Subcontracting Receipt",
]

sqlite_search = ["openledger.stock.doctype.item.item_search.ItemSearch"]

doc_events = {
	"*": {
		"validate": [
			"openledger.support.doctype.service_level_agreement.service_level_agreement.apply",
			"openledger.setup.doctype.transaction_deletion_record.transaction_deletion_record.check_for_running_deletion_job",
			"openledger.stock.doctype.company_restriction.company_restriction.validate_transaction_company",
		],
	},
	tuple(period_closing_doctypes): {
		"validate": "openledger.accounts.doctype.accounting_period.accounting_period.validate_accounting_period_on_doc_save",
	},
	("Item", "Customer", "Supplier"): {
		"validate": "openledger.stock.doctype.company_restriction.company_restriction.validate_allowed_companies",
	},
	"User": {
		"validate": "openledger.setup.doctype.employee.employee.validate_employee_role",
		"on_update": [
			"openledger.portal.utils.set_default_role",
			"openledger.setup.doctype.employee.employee.update_preferred_email",
		],
	},
	"Communication": {
		"on_update": [
			"openledger.support.doctype.service_level_agreement.service_level_agreement.on_communication_update",
			"openledger.support.doctype.issue.issue.set_first_response_time",
			"openledger.support.doctype.issue.issue.reopen_issue_without_sla",
		],
		"after_insert": [
			"openledger.crm.utils.link_communications_with_prospect",
			"openledger.crm.utils.update_modified_timestamp",
		],
	},
	"Event": {
		"after_insert": "openledger.crm.utils.link_events_with_prospect",
	},
	"Contact Us Settings": {
		"on_update": "openledger.crm.utils.disable_opportunity_creation_on_contact_us_disabled",
	},
	"Sales Invoice": {
		"on_submit": [
			"openledger.regional.italy.utils.sales_invoice_on_submit",
		],
		"on_cancel": [
			"openledger.regional.italy.utils.sales_invoice_on_cancel",
		],
		"on_trash": "openledger.regional.check_deletion_permission",
	},
	"Purchase Invoice": {
		"validate": [
			"openledger.regional.united_arab_emirates.utils.update_grand_total_for_rcm",
			"openledger.regional.united_arab_emirates.utils.validate_returns",
		],
	},
	"Payment Entry": {
		"on_trash": "openledger.regional.check_deletion_permission",
	},
	"Company": {
		"after_rename": "openledger.regional.rename_vat_settings",
	},
	"Address": {
		"validate": [
			"openledger.regional.italy.utils.set_state_code",
		],
	},
	"Contact": {
		"on_trash": "openledger.support.doctype.issue.issue.update_issue",
		"on_update": "openledger.telephony.doctype.call_log.call_log.link_existing_conversations",
		"validate": ["openledger.crm.utils.update_lead_phone_numbers"],
	},
	"Lead": {
		"on_update": "openledger.telephony.doctype.call_log.call_log.link_existing_conversations",
	},
	"Email Unsubscribe": {
		"after_insert": "openledger.crm.doctype.email_campaign.email_campaign.unsubscribe_recipient"
	},
	"Integration Request": {
		"validate": "openledger.accounts.doctype.payment_request.payment_request.validate_payment"
	},
	# after the controller's validate and the doctype's own validate hooks above, so the terms see the values they set
	(
		"Quotation",
		"Sales Order",
		"Delivery Note",
		"Sales Invoice",
		"POS Invoice",
		"Supplier Quotation",
		"Purchase Order",
		"Purchase Receipt",
		"Purchase Invoice",
		"Material Request",
		"Request for Quotation",
	): {
		"validate": "openledger.setup.doctype.terms_and_conditions.terms_and_conditions.set_terms",
	},
}

# function should expect the variable and doc as arguments
naming_series_variables_list = ["FY", "TFY", "ABBR", "MM", "DD", "YY", "YYYY", "JJJ", "WW"]
naming_series_variables = {
	variable: "openledger.accounts.utils.parse_naming_series_variable"
	for variable in naming_series_variables_list
}

auto_cancel_exempted_doctypes = [
	"Payment Entry",
	"GL Entry",
	"Stock Ledger Entry",
	"Payment Ledger Entry",
	"Advance Payment Ledger Entry",
	"Account Closing Balance",
	"Asset Depreciation Schedule",
]

scheduler_events = {
	"cron": {
		"0/15 * * * *": [
			"openledger.manufacturing.doctype.bom_update_log.bom_update_log.resume_bom_cost_update_jobs",
			"openledger.stock.doctype.repost_item_valuation.repost_item_valuation.run_parallel_reposting",
		],
		# Daily but offset by 45 minutes
		"45 0 * * *": [],
	},
	"hourly": [
		"openledger.projects.doctype.project.project.hourly_reminder",
		"openledger.support.doctype.service_level_agreement.service_level_agreement.fail_overdue_agreements",
	],
	"hourly_long": [],
	"hourly_maintenance": [
		"openledger.crm.doctype.appointment.appointment.handle_expired_unverified_appointments",
		"openledger.stock.doctype.repost_item_valuation.repost_item_valuation.repost_entries",
		"openledger.utilities.bulk_transaction.retry",
		"openledger.projects.doctype.project.project.collect_project_status",
		"openledger.projects.doctype.project.project.project_status_update_reminder",
		"openledger.openledger_integrations.doctype.plaid_settings.plaid_settings.automatic_synchronization",
		"openledger.utilities.doctype.video.video.update_youtube_data",
		"openledger.accounts.doctype.bank_transaction_rule.bank_transaction_rule.scheduler_run_rule_evaluation",
	],
	"daily": [],
	"daily_long": [],
	"daily_maintenance": [
		"openledger.support.doctype.issue.issue.auto_close_tickets",
		"openledger.crm.doctype.opportunity.opportunity.auto_close_opportunity",
		"openledger.controllers.accounts_controller.update_invoice_status",
		"openledger.accounts.doctype.fiscal_year.fiscal_year.auto_create_fiscal_year",
		"openledger.projects.doctype.task.task.set_tasks_as_overdue",
		"openledger.stock.doctype.serial_no.serial_no.update_maintenance_status",
		"openledger.buying.doctype.supplier_scorecard.supplier_scorecard.refresh_scorecards",
		"openledger.setup.doctype.company.company.cache_companies_monthly_sales_history",
		"openledger.assets.doctype.asset.asset.update_maintenance_status",
		"openledger.assets.doctype.asset.asset.make_post_gl_entry",
		"openledger.crm.doctype.contract.contract.update_status_for_contracts",
		"openledger.projects.doctype.project.project.update_project_sales_billing",
		"openledger.projects.doctype.project.project.send_project_status_email_to_users",
		"openledger.quality_management.doctype.quality_review.quality_review.review",
		"openledger.support.doctype.service_level_agreement.service_level_agreement.check_agreement_status",
		"openledger.crm.doctype.email_campaign.email_campaign.send_email_to_leads_or_contacts",
		"openledger.crm.doctype.email_campaign.email_campaign.set_email_campaign_status",
		"openledger.selling.doctype.quotation.quotation.set_expired_status",
		"openledger.buying.doctype.supplier_quotation.supplier_quotation.set_expired_status",
		"openledger.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.send_auto_email",
		"openledger.accounts.utils.auto_create_exchange_rate_revaluation_daily",
		"openledger.accounts.utils.run_ledger_health_checks",
		"openledger.assets.doctype.asset_maintenance_log.asset_maintenance_log.update_asset_maintenance_log_status",
		"openledger.stock.reorder_item.reorder_item",
		"openledger.accounts.doctype.process_subscription.process_subscription.create_subscription_process",
		"openledger.setup.doctype.email_digest.email_digest.send",
		"openledger.manufacturing.doctype.bom_update_tool.bom_update_tool.auto_update_latest_price_in_all_boms",
		"openledger.crm.utils.open_leads_opportunities_based_on_todays_event",
		"openledger.assets.doctype.asset.depreciation.post_depreciation_entries",
	],
	"weekly": [
		"openledger.accounts.utils.auto_create_exchange_rate_revaluation_weekly",
		"openledger.stock.stock_ledger_audit.audit_stock_ledger_entries",
	],
	"monthly_long": [
		"openledger.accounts.deferred_revenue.process_deferred_accounting",
		"openledger.accounts.utils.auto_create_exchange_rate_revaluation_monthly",
	],
}

email_brand_image = "assets/openledger/images/openledger-logo.png"

default_mail_footer = """
	<span>
		Sent via
		<a class="text-muted" href="https://github.com/Slayknoxx/ERP" target="_blank">
			OpenLedger
		</a>
	</span>
"""

get_translated_dict = {("doctype", "Global Defaults"): "frappe.geo.country_info.get_translated_dict"}

get_site_info = "openledger.utilities.get_site_info"

payment_gateway_enabled = "openledger.accounts.utils.create_payment_gateway_account"

communication_doctypes = ["Customer", "Supplier"]

advance_payment_receivable_doctypes = ["Sales Order"]
advance_payment_payable_doctypes = ["Purchase Order"]

invoice_doctypes = ["Sales Invoice", "Purchase Invoice"]

# Default accounts of a Company. Other apps add their own purposes the same way.
company_default_accounts = ["openledger.accounts.default_accounts.get_openledger_purposes"]

bank_reconciliation_doctypes = [
	"Payment Entry",
	"Journal Entry",
	"Purchase Invoice",
	"Sales Invoice",
]

accounting_dimension_doctypes = [
	"GL Entry",
	"Payment Ledger Entry",
	"Sales Invoice",
	"Purchase Invoice",
	"Payment Entry",
	"Asset",
	"Stock Entry",
	"Budget",
	"Delivery Note",
	"Sales Invoice Item",
	"Purchase Invoice Item",
	"Purchase Order Item",
	"Sales Order Item",
	"Journal Entry Account",
	"Journal Entry Template Account",
	"Material Request Item",
	"Delivery Note Item",
	"Purchase Receipt Item",
	"Stock Entry Detail",
	"Payment Entry Deduction",
	"Sales Taxes and Charges",
	"Purchase Taxes and Charges",
	"Shipping Rule",
	"Landed Cost Item",
	"Landed Cost Taxes and Charges",
	"Asset Value Adjustment",
	"Asset Repair",
	"Asset Capitalization",
	"Loyalty Program",
	"Stock Reconciliation",
	"POS Profile",
	"Opening Invoice Creation Tool",
	"Opening Invoice Creation Tool Item",
	"Subscription",
	"Subscription Plan",
	"POS Invoice",
	"POS Invoice Item",
	"Purchase Order",
	"Purchase Receipt",
	"Sales Order",
	"Subcontracting Order",
	"Subcontracting Order Item",
	"Subcontracting Receipt",
	"Subcontracting Receipt Item",
	"Account Closing Balance",
	"Supplier Quotation",
	"Supplier Quotation Item",
	"Request for Quotation Item",
	"Payment Reconciliation",
	"Payment Reconciliation Allocation",
	"Payment Request",
	"Asset Movement Item",
	"Asset Depreciation Schedule",
	"Advance Taxes and Charges",
]

subscription_doctypes = ["Sales Invoice", "Purchase Invoice", "Payment Request", "POS Invoice"]

get_matching_queries = (
	"openledger.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.get_matching_queries"
)

get_amounts_not_reflected_in_system_for_bank_reconciliation_statement = "openledger.accounts.report.bank_reconciliation_statement.bank_reconciliation_statement.get_amounts_not_reflected_in_system_for_bank_reconciliation_statement"

get_payment_entries_for_bank_clearance = (
	"openledger.accounts.doctype.bank_clearance.bank_clearance.get_payment_entries_for_bank_clearance"
)

get_entries_for_bank_clearance_summary = "openledger.accounts.report.bank_clearance_summary.bank_clearance_summary.get_entries_for_bank_clearance_summary"

get_entries_for_bank_reconciliation_statement = "openledger.accounts.report.bank_reconciliation_statement.bank_reconciliation_statement.get_entries_for_bank_reconciliation_statement"

regional_overrides = {
	"France": {"openledger.tests.test_regional.test_method": "openledger.regional.france.utils.test_method"},
	"United Arab Emirates": {
		"openledger.controllers.taxes_and_totals.update_itemised_tax_data": "openledger.regional.united_arab_emirates.utils.update_itemised_tax_data",
		"openledger.accounts.doctype.purchase_invoice.purchase_invoice.make_regional_gl_entries": "openledger.regional.united_arab_emirates.utils.make_regional_gl_entries",
	},
	"Saudi Arabia": {
		"openledger.controllers.taxes_and_totals.update_itemised_tax_data": "openledger.regional.united_arab_emirates.utils.update_itemised_tax_data"
	},
	"Italy": {
		"openledger.controllers.taxes_and_totals.update_itemised_tax_data": "openledger.regional.italy.utils.update_itemised_tax_data",
		"openledger.controllers.accounts_controller.validate_regional": "openledger.regional.italy.utils.sales_invoice_validate",
	},
}
user_data_fields = [
	{
		"doctype": "Lead",
		"filter_by": "email_id",
		"redact_fields": ["phone", "mobile_no", "fax", "website", "lead_name"],
	},
	{
		"doctype": "Opportunity",
		"filter_by": "contact_email",
		"redact_fields": ["contact_mobile", "contact_display", "customer_name"],
	},
]


# OpenLedger doctypes for Global Search
global_search_doctypes = {
	"Default": [
		{"doctype": "Customer", "index": 0},
		{"doctype": "Supplier", "index": 1},
		{"doctype": "Item", "index": 2},
		{"doctype": "Sales Invoice", "index": 3},
		{"doctype": "Purchase Invoice", "index": 4},
		{"doctype": "Sales Order", "index": 5},
		{"doctype": "Purchase Order", "index": 6},
		{"doctype": "Quotation", "index": 7},
		{"doctype": "Delivery Note", "index": 8},
		{"doctype": "Purchase Receipt", "index": 9},
		{"doctype": "Payment Entry", "index": 10},
		{"doctype": "Journal Entry", "index": 11},
		{"doctype": "Lead", "index": 12},
		{"doctype": "Opportunity", "index": 13},
		{"doctype": "Supplier Quotation", "index": 14},
		{"doctype": "Material Request", "index": 15},
		{"doctype": "Stock Entry", "index": 16},
		{"doctype": "Work Order", "index": 17},
		{"doctype": "BOM", "index": 18},
		{"doctype": "Project", "index": 19},
		{"doctype": "Task", "index": 20},
		{"doctype": "Issue", "index": 21},
		{"doctype": "Asset", "index": 22},
		{"doctype": "Serial No", "index": 23},
		{"doctype": "Batch", "index": 24},
		{"doctype": "Employee", "index": 25},
	],
}

ignore_links_on_delete = [
	"Asset Activity",
	"Tax Withholding Entry",
]

additional_timeline_content = {"*": ["openledger.telephony.doctype.call_log.call_log.get_linked_call_logs"]}


extend_bootinfo = [
	"openledger.support.doctype.service_level_agreement.service_level_agreement.add_sla_doctypes",
	"openledger.startup.boot.bootinfo",
]


default_log_clearing_doctypes = {
	"Repost Item Valuation": 60,
}

export_python_type_annotations = True

# Send non-GET requests for OpenLedger's endpoints as native `application/json`
# bodies instead of form-encoded, per-key JSON-stringified values.
use_json_request_body = True

fields_for_group_similar_items = ["qty", "amount"]

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
ignore_translatable_strings_from = ["frappe"]
require_type_annotated_api_methods = True

repost_allowed_doctypes = [
	"Sales Invoice",
	"Purchase Invoice",
	"Journal Entry",
	"Payment Entry",
	"Purchase Receipt",
]


# Data Import
# -----------
# Import a Customer or Supplier with its contacts and addresses in one file.
data_import_providers = {
	"Customer": "openledger.utilities.party_import_provider.PartyImportProvider",
	"Supplier": "openledger.utilities.party_import_provider.PartyImportProvider",
}

# Expose method source code through the API discovery endpoints. Safe for open
# source apps and helps API clients understand what a method does.
expose_discovery_source = True

# Financial Report Template
# -------------------------
# Methods that "Custom API" rows of a Financial Report Template can call, as exact dotted paths.
# A method must also be whitelisted and permit GET. It runs as the user who runs the report,
# so it must check that user's permissions and must not change data.
# financial_report_template_methods = ["my_app.financial_reports.get_kpi_data"]
financial_report_template_methods = []
