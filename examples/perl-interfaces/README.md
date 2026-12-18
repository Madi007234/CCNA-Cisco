# Read interface status with Perl

Run this from the repository root with Perl 5 installed. It uses only core modules, including JSON::PP. On Windows, Strawberry Perl is one way to provide the `perl` command.

```sh
perl examples/perl-interfaces/report.pl examples/perl-interfaces/sample.txt
perl examples/perl-interfaces/interfaces.t
```

The input is a saved `show ip interface brief` listing. The script does not connect to any device. Compare `administratively down/down` with `up/down`, and explain why the second case needs a different troubleshooting step. Review [network management](../../course/ensa/10-network-management.md) before interpreting a capture from your own lab.
