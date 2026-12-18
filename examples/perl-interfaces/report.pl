use strict;
use warnings;
use FindBin;
use lib $FindBin::Bin;
use Interfaces qw(parse_interfaces);
use JSON::PP;

if (@ARGV != 1) {
    die "Usage: perl report.pl SHOW_IP_INTERFACE_BRIEF.txt\n";
}
open my $input, '<', $ARGV[0] or die "Cannot read $ARGV[0]: $!\n";
local $/;
my $text = <$input> // '';
my $report = parse_interfaces($text);
die "No interface rows recognized\n" unless @$report;
print JSON::PP->new->canonical->pretty->encode($report);
