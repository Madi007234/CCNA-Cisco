use strict;
use warnings;
use FindBin;
use lib $FindBin::Bin;
use Interfaces qw(parse_interfaces);
use Test::More;

open my $sample, '<', "$FindBin::Bin/sample.txt" or die $!;
local $/;
my $text = <$sample>;
my $rows = parse_interfaces($text);
is(scalar @$rows, 4, 'ignore header and prompt lines');
is_deeply([map { $_->{state} } @$rows],
    [qw(operational disabled line-protocol-down link-down)], 'differentiate interface states');
is($rows->[0]{interface}, 'GigabitEthernet0/0', 'retain interface name');
is($rows->[1]{address}, 'unassigned', 'retain unassigned instead of inventing an address');
$text =~ s/\n/\r\n/g;
is_deeply(parse_interfaces($text), $rows, 'capture with CRLF has the same report');
is_deeply(parse_interfaces("invalid input\n"), [], 'ignore non-table input');
done_testing;
