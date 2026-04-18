# RegisterBot

A minimal CPU simulator built in pure Python. It implements a complete fetch-decode-execute cycle from scratch, featuring an 8-register architecture, an ALU, and a local LLM acting as a real-time execution narrator.

## Tech Stack
* **Core VM:** Pure Python
* **UI:** `rich` (for terminal rendering)
* **Narration:** `ollama` (Local LLM inference)

## Architecture Overview
RegisterBot operates on a simulated hardware model:
* **8 Registers:** `R0` through `R7` for storing immediate state.
* **Control Unit:** A Program Counter (PC) to track memory addresses and a Zero Flag (ZF) for conditional branching.
* **Instruction Decoder:** Parses a custom assembly-like Instruction Set Architecture (ISA).
* **ALU:** Handles arithmetic and logical operations (`ADD`, `SUB`, `MUL`, `CMP`).

### Supported Instruction Set
* `MOV [reg] [val/reg]`: Move value or register contents into a register.
* `ADD [reg] [val/reg]`: Add value to register.
* `SUB [reg] [val/reg]`: Subtract value from register.
* `MUL [reg] [val/reg]`: Multiply register by value.
* `CMP [reg] [val/reg]`: Compare two values, sets Zero Flag if equal.
* `JMP [addr]`: Unconditional jump to memory address.
* `JZ [addr]`: Jump to address if Zero Flag is True.
* `JNZ [addr]`: Jump to address if Zero Flag is False.
* `HALT`: Terminate execution.

## Getting Started

1. Install dependencies:
   ```bash
   pip install rich ollama