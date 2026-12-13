#include <stdint.h>
#include <stdio.h>
#include <string.h>

static uint8_t rol8(uint8_t v, unsigned int r) {
    return (uint8_t)((v << r) | (v >> (8U - r)));
}

/* Expected transformed bytes for key "KESHAV-RE-2026" */
static const uint8_t EXPECTED[14] = {
    0xf1, 0xfd, 0xb9, 0x20, 0x08, 0x40, 0x91, 0x78, 0x28, 0xfd, 0x9d, 0xa1, 0xa5, 0xa1
};

__attribute__((noinline))
static int verify_key(const char *input) {
    if (strlen(input) != 14) return 0;
    for (size_t i = 0; i < 14; i++) {
        uint8_t b = (uint8_t)input[i];
        uint8_t t = rol8((uint8_t)(b ^ (uint8_t)(0x37U + i * 3U)), 2U);
        if (t != EXPECTED[i]) return 0;
    }
    return 1;
}

int main(int argc, char **argv) {
    if (argc != 2) {
        fprintf(stderr, "Usage: %s <license_key>\n", argv[0]);
        return 2;
    }
    if (verify_key(argv[1])) {
        puts("[+] Access granted: valid license key.");
        return 0;
    } else {
        puts("[-] Invalid license key.");
        return 1;
    }
}
