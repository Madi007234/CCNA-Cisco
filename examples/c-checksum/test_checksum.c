#include "checksum.h"
#include <assert.h>

int main(void)
{
    const uint8_t example[] = {0x00, 0x01, 0xf2, 0x03, 0xf4, 0xf5, 0xf6, 0xf7};
    const uint8_t with_checksum[] = {
        0x00, 0x01, 0xf2, 0x03, 0xf4, 0xf5, 0xf6, 0xf7, 0x22, 0x0d
    };
    const uint8_t odd[] = {0x01, 0x02, 0x03};
    assert(internet_checksum(NULL, 0) == 0xffff);
    assert(internet_checksum(example, sizeof example) == 0x220d);
    assert(internet_checksum(with_checksum, sizeof with_checksum) == 0x0000);
    assert(internet_checksum(odd, sizeof odd) == 0xfbfd);
    return 0;
}
