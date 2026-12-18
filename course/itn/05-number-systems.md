# 05. Number Systems

## Learning objectives

- Convert a decimal octet to binary and back using place values.
- Read hexadecimal digits as groups of four bits.
- Use binary AND to compute an IPv4 network address.

## Worked example

An eight-bit octet has place values of 128, 64, 32, 16, 8, 4, 2, and 1 from left to right. The number 178 is 128 + 32 + 16 + 2, so its binary representation is `10110010`. Split it into two groups. `1011` is B and `0010` is 2, giving the hexadecimal value `B2`.

| Decimal | Binary | Hexadecimal |
| ---: | --- | --- |
| 0 | 00000000 | 00 |
| 42 | 00101010 | 2A |
| 178 | 10110010 | B2 |
| 255 | 11111111 | FF |

Binary AND produces a 1 only when both input bits are 1. For 192.168.74.178/27, the mask is 255.255.255.224. The final octet of the mask is `11100000`. Apply AND: `10110010 AND 11100000 = 10100000`, which is 160. The network address is 192.168.74.160.

A /27 block increments by 32 in the last octet. The next network starts at 192.168.74.192, so the last address in the current block is 192.168.74.191. In a typical /27 LAN, the usable host addresses are .161-.190. Hexadecimal is useful for reading IPv6 and MAC addresses. For example, `2001` is `0010 0000 0000 0001`.

## How it works

```mermaid
flowchart LR
    I["IP bits"] --> G["Bitwise AND"]
    M["Mask bits"] --> G
    G --> N["Network address"]
    N --> R["Identify the address block"]
```

1. A /27 keeps 27 network bits and leaves 5 host bits. The final octet therefore keeps its first 3 bits, and every other last-octet bit becomes zero in the network address.
2. With 5 host bits there are `2^5 = 32` addresses. For 192.168.74.160/27 the last address comes from adding `32 - 1` to 160, not from adding 32. The next block starts at .192.
3. To catch an off-by-one error, verify that .191 still produces .160 under AND, while .192 produces .192. The same reasoning works for block boundaries elsewhere in an IPv4 address.

## Hands-on practice

1. Without a calculator, convert 91 and 214 from decimal to binary and hexadecimal.
2. For 192.168.75.214/26, calculate the network address, broadcast address, and usable host range.
3. Check your work by writing the result in binary and showing that the host bits of the network address are all zero.
4. Break MAC address `02:00:00:00:00:5B` into octets and write only the first and last octets in binary.

## Verify and troubleshoot

91 is `01011011` or `5B`. 214 is `11010110` or `D6`. A /26 has two network bits in the last octet, and the final octet of the mask is 192. The network address ends in .192, the broadcast address in .255, and the host range is .193-.254. The first MAC octet is `00000010`, and the last is `01011011`.

Do not confuse an IPv4 octet with a 16-bit IPv6 group. Write down which base you are using if a value such as `10` is ambiguous. Keep leading zeros when the position of a bit matters. For IPv4 subnetting, compare the block-size calculation with binary AND if you are unsure.

## Self-check

1. How many bits does one hexadecimal digit represent? Four.
2. What is 192 in binary? `11000000`.
3. Can you assign a conventional IPv4 LAN's broadcast address to a PC? No. It is reserved for broadcasts to that IPv4 subnet.
