# Static & Dynamic Reverse Engineering Notes

## 1. Compiler Optimization Artifacts (`checksum_loop`: `-O0` vs `-O3`)
- **`-O0` (`0x11f4`):** Emits a full frame-pointer prologue (`push rbp; mov rbp, rsp`) and spills `buf`, `n`, `acc`, and loop counter `i` onto the stack (`[rbp-0x20]` through `[rbp-0x8]`), causing memory traffic on every iteration.
- **`-O3` (`0x1380`):** Removes the stack frame entirely, guards against `n == 0` (`test rsi, rsi; je 0x13c0`), converts index-based iteration into end-pointer comparison (`add rsi, rdi` / `cmp rsi, rdi`), and inserts multi-byte `nop` padding before `0x13a0` to align the hot loop on a 16-byte boundary.
- **Strength reduction:** Both builds avoid `imul` for `acc * 33`, computing `(acc << 5) + acc` via `shl` + `lea`/`add`.

## 2. System V AMD64 ABI (`02_stack_abi_O0`)
- Captured via `scripts/gdb_trace.py` on `mix_eight_args(10, 20, 30, 40, 50, 60, 70, 80)`.
- First 6 integer arguments map to `rdi` (`0xa`), `rsi` (`0x14`), `rdx` (`0x1e`), `rcx` (`0x28`), `r8` (`0x32`), and `r9` (`0x3c`); arguments 7 and 8 (`70`, `80`) are passed on the stack; return value `0xcafebc8e` is placed in `rax`.

## 3. Stripped Binary Analysis (`03_crackme_stripped`)
- Stripping reduced binary size from `20,072 B` to `14,488 B` and `nm` symbols from `35` to `0`, while `.text` remained unchanged (`428 B`, `137` instructions).
- Inverting the byte-wise `rol8(b ^ (0x37 + i * 3), 2)` routine in `scripts/solve_crackme.py` recovers `KESHAV-RE-2026` and passes verification with exit code `0`.
