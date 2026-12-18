# Compute an Internet checksum in C

Read two bytes at a time as a big-endian word, add all words with end-around carry, then invert the 16-bit result. An odd final byte is the high byte of a padded word. This is an arithmetic exercise on fixed byte arrays. It neither builds nor sends traffic.

From this directory, use GCC or Clang:

```sh
cc -std=c99 -Wall -Wextra -Werror checksum.c demo.c -o checksum
./checksum
cc -std=c99 -Wall -Wextra -Werror checksum.c test_checksum.c -o test_checksum
./test_checksum
```

In PowerShell with MinGW, use `gcc` in place of `cc` and run `.\checksum.exe` and `.\test_checksum.exe`. The demo prints `0x220d`, and the tests exit silently when they pass. This checksum is not Ethernet's CRC and does not provide cryptographic integrity. See the [network layer notes](../../course/itn/08-network-layer.md).
