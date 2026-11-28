use strict;
use warnings;
use WebminCore;

init_config();
foreign_require('webmin', 'webmin-lib.pl');
webmin::grant_user_module(['root'], ['turnkey-odoo']);
