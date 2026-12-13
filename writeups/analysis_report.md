# ELF Compiler Artifact & Binary Diff Report

| Binary | File Size (B) | `.text` Size (B) | Symbols | Total Instrs | `mov*` | `push/pop` | Top Mnemonics |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `01_control_flow_O0` | 18320 | 689 | 34 | 219 | 67 | 14 | mov:63, jmp:19, cmp:15, je:13 |
| `01_control_flow_O3` | 16272 | 870 | 36 | 262 | 64 | 9 | mov:47, xor:26, add:23, ret:17 |
| `02_stack_abi_O0` | 17696 | 485 | 31 | 146 | 47 | 12 | mov:47, add:11, push:9, ret:8 |
| `02_stack_abi_O3` | 16064 | 403 | 32 | 118 | 17 | 7 | mov:17, add:9, ret:9, lea:9 |
| `03_crackme_unstripped` | 20072 | 428 | 35 | 137 | 18 | 12 | mov:17, jmp:12, nop:10, call:9 |
| `03_crackme_stripped` | 14488 | 428 | 0 | 137 | 18 | 12 | mov:17, jmp:12, nop:10, call:9 |
