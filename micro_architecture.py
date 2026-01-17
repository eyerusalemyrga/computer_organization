import time
class Memory:
    def __init__(self, size=256):
        self.storage = [0] * size

    def write(self, address, value):
        self.storage[address] = value

    def read(self, address):
        return self.storage[address]

class ThreeBusProcessor:
    def __init__(self, memory):
        self.memory = memory
        self.registers = [0] * 8
        self.pc = 0
        self.ir = None
        self.bus_a = 0
        self.bus_b = 0
        self.bus_c = 0
        self.halted = False

    def log_state(self, phase_name):
        print(f"[{phase_name}] PC: {self.pc} | IR: {self.ir}")
        print(f" Registers: {self.registers}")
        print(f" Bus State: A={self.bus_a}, B={self.bus_b}, C={self.bus_c}")
        print("-" * 50)

    def fetch(self):
        if self.halted: return
        print(f"CLOCK CYCLE START: PC Address {self.pc}")
        self.ir = self.memory.read(self.pc)
        self.pc += 1
        self.log_state("FETCH COMPLETE")

    def decode_and_execute(self):
        if self.halted or not self.ir: return
        opcode = self.ir[0]
        
        print(f"DECODE: {opcode} {self.ir[1:] if len(self.ir)>1 else ''}] ", end="")
        self.log_state("")

        if opcode == 'LOAD':
            reg_idx, mem_addr = self.ir[1], self.ir[2]
            value = self.memory.read(mem_addr)
            self.bus_c = value
            self.registers[reg_idx] = self.bus_c
            print(f" Hardware Action Loaded value {value} from Mem[{mem_addr}] to R{reg_idx}")

        elif opcode == 'STORE':
            reg_idx, mem_addr = self.ir[1], self.ir[2]
            value = self.registers[reg_idx]
            self.bus_a = value
            self.memory.write(mem_addr, value)
            print(f" [Hardware Action] Stored R{reg_idx} ({value}) into Mem[{mem_addr}]")

        elif opcode == 'ADD':
            dest, src1, src2 = self.ir[1], self.ir[2], self.ir[3]
            self.bus_a = self.registers[src1]
            self.bus_b = self.registers[src2]
            self.bus_c = self.bus_a + self.bus_b
            self.registers[dest] = self.bus_c
            print(f" [ALU Action] {self.bus_a} + {self.bus_b} = {self.bus_c}")

        elif opcode == 'HALT':
            self.halted = True
        
        self.log_state("EXECUTE COMPLETE")
ram = Memory()
ram.write(100, 25) 
ram.write(101, 15) 
program = [
    ('LOAD', 4, 100),   
    ('LOAD', 5, 101),    
    ('ADD', 6, 4, 5),    
    ('STORE', 6, 200),   
    ('HALT',)
]

for i, instr in enumerate(program):
    ram.write(i, instr)

cpu = ThreeBusProcessor(ram)
print("Initializing Three-Bus Microarchitecture Simulation...")
print("-" * 60)
print(f"[SETUP] Memory Initialized: Address 100 = 25, Address 101 = 15")

while not cpu.halted:
    cpu.fetch()
    cpu.decode_and_execute()

print("[SYSTEM] Simulation Halted.")
print("[VERIFICATION]")
print(f"Final Result at Memory Address 200: {ram.read(200)}")
