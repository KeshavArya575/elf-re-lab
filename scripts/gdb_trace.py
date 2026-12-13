"""
GDB Python extension to trace System V AMD64 ABI register arguments and return values.

Usage inside GDB:
    gdb -batch -ex "source scripts/gdb_trace.py" -ex "trace-fn mix_eight_args" -ex "run" build/02_stack_abi_O0
"""
import json
import gdb

TRACE_LOG = []


class ABIFinishBP(gdb.FinishBreakpoint):
    def __init__(self, fn_name, entry_state):
        super().__init__(internal=True)
        self.fn_name = fn_name
        self.entry_state = entry_state

    def stop(self):
        rax = int(gdb.parse_and_eval("$rax")) & 0xFFFFFFFFFFFFFFFF
        self.entry_state["return_rax"] = hex(rax)
        TRACE_LOG.append(self.entry_state)
        print(f"[gdb_trace] {self.fn_name} returned {hex(rax)}")
        return False


class ABIEntryBP(gdb.Breakpoint):
    def __init__(self, fn_name):
        super().__init__(fn_name, internal=False)
        self.fn_name = fn_name

    def stop(self):
        regs = {}
        for r in ("rdi", "rsi", "rdx", "rcx", "r8", "r9", "rsp", "rbp"):
            regs[r] = hex(int(gdb.parse_and_eval(f"${r}")) & 0xFFFFFFFFFFFFFFFF)
        entry = {"function": self.fn_name, "registers": regs}
        ABIFinishBP(self.fn_name, entry)
        return False


class TraceFnCommand(gdb.Command):
    def __init__(self):
        super().__init__("trace-fn", gdb.COMMAND_USER)

    def invoke(self, arg, from_tty):
        fn = arg.strip()
        if not fn:
            print("Usage: trace-fn <function_name>")
            return
        ABIEntryBP(fn)
        print(f"[gdb_trace] Armed System V AMD64 ABI tracer on '{fn}'")


class DumpTraceCommand(gdb.Command):
    def __init__(self):
        super().__init__("dump-trace", gdb.COMMAND_USER)

    def invoke(self, arg, from_tty):
        out = arg.strip() or "abi_trace.json"
        with open(out, "w", encoding="utf-8") as f:
            json.dump(TRACE_LOG, f, indent=2)
        print(f"[gdb_trace] Wrote {len(TRACE_LOG)} trace record(s) to {out}")


TraceFnCommand()
DumpTraceCommand()
