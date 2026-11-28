Odoo - From ERP to CRM, eCommerce to CMS
========================================

`Odoo`_ is an all-in-one business management suite of mobile-friendly web
apps that integrates everything you need to grow your business: CRM,
website content management, project management, human resources,
accounting, invoicing and more. Odoo apps integrate seamlessly to
provide a full-featured open source ERP, but can also be used
stand-alone. Python programmers can develop their own app modules, or
choose from an array of free open source such as those provided by OCA_;
or paid commercial ones.

This appliance includes all the standard features in `TurnKey Core`_:

- Odoo configurations for TurnKey v19.x:

    - Odoo 19 Community installed from Odoo's official package repository.
    - Includes modules from base install of Odoo.
    - Includes the patched wkhtmltopdf 0.12.6 report renderer required by Odoo.

- **Security note**: Odoo application updates require supervision and are not
  configured to install automatically. Refresh APT metadata, check the official
  daily channel with ``odoo-update --check``, back up the database, then apply
  the selected APT update.

- SSL support out of the box.
- `Adminer`_ administration frontend for PostgreSQL (listening on
  port 12322 - uses SSL).
- Webmin modules for configuring Apache2, PostgreSQL and Postfix.

**Set up your company**

The initial database is ready for your business. Sign in as ``admin``, open
**Settings > Users & Companies > Companies**, and edit **My Company**.

**Use another database**

Use **Manage Databases** on the login page to create, duplicate or restore a
database. Open **Odoo Primary Database** in Webmin, or choose **Confconsole >
Advanced Menu > Reconfigure > Odoo primary database**. Select the database and confirm
the switch. Odoo restarts, and the public website and sign-ins use the selected
database. Sign in with that database's administrator credentials.

Hosting multiple websites on different domains requires configuring Odoo's
domain-to-database filter. Review Odoo's deployment documentation before
changing the primary-database routing for a multi-site installation.

**Notice for special Odoo Localization**

In case you run a L10n Odoo Localization you will need other PIP Packages
and Libs installed on your system, please check your localization support on
OCA_.

Credentials *(passwords set at first boot)*
-------------------------------------------

**Note**: the Odoo password set at firstboot applies to both the Odoo
admin account (example app) AND the masterpassword  - however these can be
changed individually after firstboot.

-  Webmin, SSH: username **root**
-  PostgreSQL, Adminer: username **postgres**
-  Odoo Master Account: **admin**

.. _Odoo: https://www.odoo.com/
.. _TurnKey Core: https://www.turnkeylinux.org/core
.. _Adminer: https://www.adminer.org/
.. _OCA: https://github.com/OCA
