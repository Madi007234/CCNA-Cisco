#include "checksum.h"

uint16_t internet_checksum(const uint8_t *bytes, size_t len)
{
    uint32_t sum = 0;
    while (len >= 2) {
        sum += ((uint32_t)bytes[0] << 8) | bytes[1];
        sum = (sum & 0xffffu) + (sum >> 16);
        bytes += 2;
        len -= 2;
    }
    if (len == 1) {
        sum += (uint32_t)bytes[0] << 8;
        sum = (sum & 0xffffu) + (sum >> 16);
    }
    return (uint16_t)~sum;
}
