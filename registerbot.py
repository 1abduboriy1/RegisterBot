import time
import ollama
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.live import Live

class RegisterBot:
    def __init__(self, model="llama3.2"):
        self.registers = {f"R{i}": 0 for i in range(8)}
        self.pc = 0
        self.zf = False 
        self.running = False
        self.console = Console()
        self.model = model

    def get_val(self, operand):
        if operand in self.registers:
            return self.registers[operand]
        return int(operand)

    def decode_and_execute(self, instruction):
        parts = instruction.split()
        op = parts[0]

        if op == "MOV":
            self.registers[parts[1]] = self.get_val(parts[2])
            self.pc += 1
        elif op == "ADD":
            self.registers[parts[1]] += self.get_val(parts[2])
            self.pc += 1
        elif op == "SUB":
            self.registers[parts[1]] -= self.get_val(parts[2])
            self.pc += 1
        elif op == "MUL":
            self.registers[parts[1]] *= self.get_val(parts[2])
            self.pc += 1
        elif op == "CMP":
            self.zf = (self.get_val(parts[1]) == self.get_val(parts[2]))
            self.pc += 1
        elif op == "JMP":
            self.pc = int(parts[1])
        elif op == "JZ":
            self.pc = int(parts[1]) if self.zf else self.pc + 1
        elif op == "JNZ":
            self.pc = int(parts[1]) if not self.zf else self.pc + 1
        elif op == "HALT":
            self.running = False

    def generate_ui(self, instruction, narration):
        table = Table(title="CPU State", show_header=True, header_style="bold magenta")
        table.add_column("Register", style="cyan")
        table.add_column("Value", justify="right", style="green")
        
        for reg, val in self.registers.items():
            table.add_column(reg, justify="right")
        
        row_data = [str(self.registers[f"R{i}"]) for i in range(8)]
        table.add_row(*row_data)

        status = Table.grid(padding=1)
        status.add_row(f"[bold yellow]Instruction:[/bold yellow] {instruction}")
        status.add_row(f"[bold yellow]PC:[/bold yellow] {self.pc}")
        status.add_row(f"[bold yellow]Zero Flag:[/bold yellow] {self.zf}")

        layout = Table.grid(padding=2)
        layout.add_row(table)
        layout.add_row(status)
        layout.add_row(Panel(narration, title="LLM Narrator", border_style="blue"))
        
        return layout

    def narrate(self, instruction):
        prompt = f"""
        You are an energetic, technical sports commentator watching inside a CPU. 
        The CPU just executed: '{instruction}'.
        Current State: Registers {self.registers}, Program Counter is {self.pc}, Zero Flag is {self.zf}.
        In exactly two short, punchy sentences, explain what just happened at the hardware level. Keep it dramatic.
        """
        try:
            response = ollama.chat(model=self.model, messages=[
                {'role': 'user', 'content': prompt}
            ])
            return response['message']['content'].strip()
        except Exception:
            return "Narrator offline. Ensure Ollama is running."

    def run(self, program):
        self.running = True
        self.console.clear()
        
        with Live(refresh_per_second=4) as live:
            while self.running and self.pc < len(program):
                instruction = program[self.pc]
                
                self.decode_and_execute(instruction)
                
                narration = self.narrate(instruction)
                ui = self.generate_ui(instruction, narration)
                
                live.update(ui)
                time.sleep(1.5)

if __name__ == "__main__":
    # Factorial (5!) Demo
    # R0 = Counter (starts at 5)
    # R1 = Accumulator (starts at 1)
    program = [
        "MOV R0 5",   # 0: Initialize counter
        "MOV R1 1",   # 1: Initialize result
        "CMP R0 0",   # 2: Check if counter is 0
        "JZ 7",       # 3: If 0, jump to HALT
        "MUL R1 R0",  # 4: Multiply result by counter
        "SUB R0 1",   # 5: Decrement counter
        "JMP 2",      # 6: Loop back to CMP
        "HALT"        # 7: End of program
    ]

    bot = RegisterBot(model="llama3.2")
    bot.run(program)
    print("\nExecution Finished. Final Result in R1.")