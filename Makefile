CC = gcc
CFLAGS_O0 = -O0 -g -Wall -Wextra -fno-omit-frame-pointer
CFLAGS_O3 = -O3 -Wall -Wextra

all: build_dir targets diff verify

build_dir:
	mkdir -p build

targets: build_dir
	$(CC) $(CFLAGS_O0) -o build/01_control_flow_O0 targets/01_control_flow.c
	$(CC) $(CFLAGS_O3) -o build/01_control_flow_O3 targets/01_control_flow.c
	$(CC) $(CFLAGS_O0) -o build/02_stack_abi_O0 targets/02_stack_abi.c
	$(CC) $(CFLAGS_O3) -o build/02_stack_abi_O3 targets/02_stack_abi.c
	$(CC) -O2 -g -o build/03_crackme_unstripped targets/03_crackme_license.c
	$(CC) -O2 -s -o build/03_crackme_stripped targets/03_crackme_license.c

diff: targets
	python3 scripts/elf_diff.py build/01_control_flow_O0 build/01_control_flow_O3 build/02_stack_abi_O0 build/02_stack_abi_O3 build/03_crackme_unstripped build/03_crackme_stripped > writeups/analysis_report.md
	cat writeups/analysis_report.md

verify: targets
	python3 scripts/solve_crackme.py build/03_crackme_stripped

clean:
	rm -rf build
