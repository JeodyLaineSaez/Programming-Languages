import dis
import time

def writing(task, delay):
    for i in range(1, task + 1):
        print(f"writing {i}")
        time.sleep(delay)

def reading(task, delay):
    for i in range(1, task + 1):
        print(f"reading {i}")
        time.sleep(delay)

writing(3, 2)
reading(3, 2)

dis.dis(writing)
dis.dis(reading)

write_ins = list(dis.get_instructions(writing))
read_ins = list(dis.get_instructions(reading))

ins = len(write_ins) + len(read_ins)
print(f"Instruction Count = {ins}")

def count_var_lookups(instructions):
    return sum(1 for instr in instructions if "LOAD" in instr.opname)

print("\nVariable lookups (LOAD operations):")
print("writing:", count_var_lookups(write_ins))
print("reading:", count_var_lookups(read_ins))

