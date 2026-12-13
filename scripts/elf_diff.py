#!/usr/bin/env python3
"""Compare x86-64 ELF binaries across optimization levels (-O0 vs -O3) using objdump & readelf."""
from __future__ import annotations
import collections
import pathlib
import re
import subprocess
import sys


def run_cmd(cmd: list[str]) -> str:
    return subprocess.check_output(cmd, text=True, stderr=subprocess.DEVNULL)


def analyze_elf(path: pathlib.Path) -> dict:
    size_bytes = path.stat().st_size
    sec_out = run_cmd(["readelf", "-S", "-W", str(path)])
    text_size = 0
    for line in sec_out.splitlines():
        m = re.search(r"\s\.text\s+\S+\s+[0-9a-f]+\s+[0-9a-f]+\s+([0-9a-f]+)", line)
        if m:
            text_size = int(m.group(1), 16)
            break

    try:
        nm_out = run_cmd(["nm", "-C", str(path)])
        sym_count = len([l for l in nm_out.splitlines() if l.strip()])
    except subprocess.CalledProcessError:
        sym_count = 0

    disasm = run_cmd(["objdump", "-d", "-M", "intel", str(path)])
    mnemonics = collections.Counter()
    instr_count = 0
    for line in disasm.splitlines():
        m = re.match(r"^\s*[0-9a-f]+:\s+(?:[0-9a-f]{2}\s+)+\s*([a-z0-9]+)", line)
        if m:
            mnemonics[m.group(1)] += 1
            instr_count += 1

    return {
        "file": path.name,
        "size_bytes": size_bytes,
        "text_bytes": text_size,
        "symbols": sym_count,
        "instructions": instr_count,
        "top_mnemonics": mnemonics.most_common(6),
        "stack_ops": mnemonics["push"] + mnemonics["pop"],
        "mov_ops": mnemonics["mov"] + mnemonics["movabs"] + mnemonics["movzx"],
    }


def main() -> None:
    if len(sys.argv) < 3:
        print("Usage: elf_diff.py <binary_a> <binary_b> [more_binaries...]")
        sys.exit(1)

    stats = [analyze_elf(pathlib.Path(arg)) for arg in sys.argv[1:]]
    lines = [
        "# ELF Compiler Artifact & Binary Diff Report",
        "",
        "| Binary | File Size (B) | `.text` Size (B) | Symbols | Total Instrs | `mov*` | `push/pop` | Top Mnemonics |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    for s in stats:
        top = ", ".join(f"{k}:{v}" for k, v in s["top_mnemonics"][:4])
        lines.append(
            f"| `{s['file']}` | {s['size_bytes']} | {s['text_bytes']} | {s['symbols']} | "
            f"{s['instructions']} | {s['mov_ops']} | {s['stack_ops']} | {top} |"
        )
    print("\n".join(lines))


if __name__ == "__main__":
    main()
