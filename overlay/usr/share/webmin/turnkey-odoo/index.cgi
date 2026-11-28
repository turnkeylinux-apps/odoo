#!/usr/bin/perl
use strict;
use warnings;
our %in;
require '../turnkey/turnkey-lib.pl';

my $post = read_input();
my $action = $post ? ($in{'action'} || '') : '';
my $page = webmin_path('/turnkey-odoo/');
my ($message, $bad);
my ($state, $unavailable) = command_json(undef, '/usr/lib/inithooks/bin/odoo-primary-database', '--webmin-status');
if ($unavailable) {
    $message = $state->{'message'} || 'Could not read the Odoo database configuration.';
    $bad = 1;
} elsif ($action eq 'switch') {
    my ($result, $failed) = command_json(undef, '/usr/lib/inithooks/bin/odoo-primary-database',
        '--webmin-switch', $in{'database'} || '', $in{'current'} || '');
    $message = $result->{'message'} || 'Could not switch the Odoo database.';
    $bad = $failed;
    ($state, $unavailable) = command_json(undef, '/usr/lib/inithooks/bin/odoo-primary-database', '--webmin-status');
} elsif ($action && $action ne 'confirm') {
    error('Choose an action on this page.');
}

view_page('Odoo primary database');
print '<style>@media (max-width: 991px) { .odoo-primary { padding-top: 1.25rem; } }</style>';
print '<div class="odoo-primary">';
message($message, $bad);
if (!$unavailable) {
    my $current = $state->{'current'} || '';
    my @databases = @{$state->{'databases'} || []};
    my $selected = $in{'database'} || '';
    if ($action eq 'confirm' && grep { $_ eq $selected } @databases) {
        print '<p>Switch from <strong>', e($current || 'automatic'), '</strong> to <strong>', e($selected), '</strong>?</p>';
        print '<p>The public website and sign-ins will use the selected database. Existing databases are kept. Odoo will restart; this can take a moment.</p>';
        print ui_form_start($page, 'post'), hidden('action', 'switch'), hidden('database', $selected), hidden('current', $current);
        print '<button class="btn btn-primary" type="submit">Switch database</button> ';
        print '<a class="btn btn-default" href="', e($page), '">Cancel</a>', ui_form_end();
    } else {
        message('Choose an available, compatible database.', 1) if $action eq 'confirm';
        print '<p>Current database: <strong>', e($current || 'automatic'), '</strong></p>';
        print '<p>Choose the database for the public website and sign-ins. Only databases compatible with this Odoo version are listed.</p>';
        if (@databases && manage_allowed()) {
            print ui_form_start($page, 'post'), hidden('action', 'confirm');
            print '<label for="database">Database</label> <select id="database" name="database" class="form-control">';
            for my $db (@databases) {
                print '<option value="', e($db), '"', ($db eq $current ? ' selected' : ''), '>', e($db), '</option>';
            }
            print '</select><p><button class="btn btn-primary" type="submit">Continue</button></p>', ui_form_end();
        } elsif (!@databases) {
            print '<p>No compatible Odoo databases are available. Create or restore one in Odoo.</p>';
        } else {
            print '<p>Your Webmin account can view these settings. Ask an administrator to select a database.</p>';
        }
    }
}
print '</div>';
turnkey_footer();
