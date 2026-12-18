#ifndef CCNA_CHECKSUM_H
#define CCNA_CHECKSUM_H

#include <stddef.h>
#include <stdint.h>

uint16_t internet_checksum(const uint8_t *bytes, size_t len);

#endif
