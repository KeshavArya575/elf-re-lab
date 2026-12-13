#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

__attribute__((noinline))
uint32_t dispatch_opcode(uint32_t op, uint32_t a, uint32_t b) {
    switch (op) {
        case 0: return a + b;
        case 1: return a - b;
        case 2: return a ^ b;
        case 3: return (a << 3) | (b & 7U);
        case 4: return a * 3U + b;
        case 5: return (a & b) ^ 0x5AU;
        default: return 0xDEADBEEFU;
    }
}

__attribute__((noinline))
uint64_t checksum_loop(const uint8_t *buf, size_t n) {
    uint64_t acc = 0x1337ULL;
    for (size_t i = 0; i < n; i++) {
        acc = (acc * 33ULL) ^ buf[i];
    }
    return acc;
}

int main(int argc, char **argv) {
    uint32_t op = (argc > 1) ? (uint32_t)atoi(argv[1]) : 3U;
    uint8_t data[16] = {1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16};
    uint32_t r1 = dispatch_opcode(op, 42, 19);
    uint64_t r2 = checksum_loop(data, sizeof(data));
    printf("op=%u dispatch=0x%x checksum=0x%llx\n", op, r1, (unsigned long long)r2);
    return 0;
}
