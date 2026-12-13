# elf-re-lab — Linux x86-64 ELF Reverse Engineering & Compiler Artifact Lab

A hands-on reverse engineering lab comparing GCC `-O0` vs `-O3` code generation, System V AMD64 ABI calling conventions, and stripped binary reversing with automated `objdump`/`readelf` diffing and GDB Python instrumentation.

## Contents
- `targets/01_control_flow.c` — Switch jump tables and loop transformations across `-O0` and `-O3`.
- `targets/02_stack_abi.c` — 8-argument function demonstrating register passing (`rdi..r9`) and stack-spilled arguments (`arg7`, `arg8`).
- `targets/03_crackme_license.c` — Stripped license-verification binary using byte-wise XOR + 8-bit rotation (`rol8`).
- `scripts/elf_diff.py` — Automated `readelf`/`objdump`/`nm` comparison script generating Markdown metrics tables.
- `scripts/gdb_trace.py` — GDB Python extension (`trace-fn` / `dump-trace`) capturing System V AMD64 registers and return values (`rax`) to JSON.
- `scripts/solve_crackme.py` — Reversed keygen verified against the stripped ELF binary.

## Quickstart
```bash
make all

# Dynamic tracing with GDB
gdb -batch \
  -ex "source scripts/gdb_trace.py" \
  -ex "trace-fn mix_eight_args" \
  -ex "run" \
  -ex "dump-trace build/abi_trace.json" \
  build/02_stack_abi_O0
```
