#include <stdint.h>
#include <stdio.h>

/* 8 integer arguments:
 * First 6 passed in rdi, rsi, rdx, rcx, r8, r9;
 * 7th and 8th spilled onto the stack under System V AMD64 ABI.
 */
__attribute__((noinline))
int64_t mix_eight_args(
    int64_t a1, int64_t a2, int64_t a3, int64_t a4,
    int64_t a5, int64_t a6, int64_t a7, int64_t a8
) {
    volatile int64_t local_tag = 0xCAFEBABEULL;
    int64_t reg_sum = (a1 + a2) ^ (a3 + a4) ^ (a5 + a6);
    int64_t stack_sum = (a7 * 7) + (a8 * 13);
    return (reg_sum + stack_sum) ^ local_tag;
}

int main(void) {
    int64_t res = mix_eight_args(10, 20, 30, 40, 50, 60, 70, 80);
    printf("mix_eight_args -> 0x%llx\n", (unsigned long long)res);
    return 0;
}
