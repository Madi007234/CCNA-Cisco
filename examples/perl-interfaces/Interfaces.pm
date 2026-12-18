package Interfaces;
use strict;
use warnings;
use Exporter 'import';
our @EXPORT_OK = qw(parse_interfaces);

sub parse_interfaces {
    my ($text) = @_;
    my @entries;
    for my $line (split /\n/, $text) {
        $line =~ s/^\s+|\s+$//g;
        my ($name, $address, $ok, $method, $status, $protocol) =
            $line =~ /\A([A-Za-z][A-Za-z0-9\/.:-]*)\s+(\S+)\s+(YES|NO)\s+(\S+)\s+(administratively down|up|down|reset|deleted)\s+(up|down)\z/;
        next unless defined $name;
        my $state =
            $status eq 'administratively down' ? 'disabled' :
            $status eq 'up' && $protocol eq 'up' ? 'operational' :
            $status eq 'up' ? 'line-protocol-down' : 'link-down';
        push @entries, { interface => $name, address => $address, state => $state };
    }
    return \@entries;
}

1;
