#include "checksum.h"
#include <stdio.h>

int main(void)
{
    const uint8_t example[] = {0x00, 0x01, 0xf2, 0x03, 0xf4, 0xf5, 0xf6, 0xf7};
    printf("Offline example checksum: 0x%04x\n",
           (unsigned)internet_checksum(example, sizeof example));
    return 0;
}
