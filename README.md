<div align="center">
    <a href="https://github.com/Slayknoxx/ERP">
        <img src="./openledger/public/images/openledger-logo.svg" alt="OpenLedger ERP Logo" height="80px" width="80px"/>
    </a>
    <h2>OpenLedger ERP</h2>
    <div align="center">
        <p>Powerful, Intuitive and Open-Source ERP</p>
    </div>

[![CI](https://github.com/Slayknoxx/ERP/actions/workflows/server-tests-mariadb.yml/badge.svg)](https://github.com/Slayknoxx/ERP/actions/workflows/server-tests-mariadb.yml)
</div>

## OpenLedger ERP

OpenLedger ERP is a free and open-source ERP system licensed under the GNU General Public License v3. It helps businesses run accounting, buying, selling, stock, manufacturing, subcontracting, assets, projects, CRM and support in one place.

### Key Features

- **Accounting**: All the tools you need to manage cash flow in one place, right from recording transactions to summarizing and analyzing financial reports.
- **Order Management**: Track inventory levels, replenish stock, and manage sales orders, customers, suppliers, shipments, deliverables, and order fulfillment.
- **Manufacturing**: Simplify the production cycle, track material consumption, plan capacity and handle subcontracting.
- **Asset Management**: Manage the full asset lifecycle, from purchase to disposal.
- **Projects**: Deliver projects on time and on budget. Track tasks, timesheets and issues by project.

### Installation

OpenLedger ERP is an application that runs on a Python/JavaScript web framework with a bench-based deployment workflow.

```bash
bench get-app https://github.com/Slayknoxx/ERP
bench --site <site-name> install-app openledger
```

For development, clone the repository and install it into a bench as the `openledger` app.

### Documentation and Support

- **Source code**: https://github.com/Slayknoxx/ERP
- **Issue tracker**: https://github.com/Slayknoxx/ERP/issues

### License

OpenLedger ERP is distributed under the GNU General Public License v3. See [license.txt](license.txt).

This project is a fork of ERPNext. Copyright notices of the original authors are retained in the source files as required by the license. See [NOTICE](NOTICE) for attribution and trademark information.
