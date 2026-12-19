import click


def execute():
	click.secho(
		"Hospitality domain is moved to a separate app and will be removed from OpenLedger in version-14.\n"
		"When upgrading to OpenLedger version-14, please install the app to continue using the Hospitality domain: https://github.com/frappe/hospitality",
		fg="yellow",
	)
