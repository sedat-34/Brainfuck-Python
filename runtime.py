import array
import os
from sys import exit, stdin, stdout

def runbinary():
    programname = input("Please input the full filename of your Brainfuck binary.\n")
    recoveredProgram = array.array("I")

    with open(programname, "rb") as f:
        itemcount = os.path.getsize(programname) // recoveredProgram.itemsize
        recoveredProgram.fromfile(f, itemcount)
        recoveredProgram.tolist()
    
    tape = [0] * 30000#Common convention
    pointer = 0
    programCounter = 0

    while programCounter < len(recoveredProgram):
        opcode = recoveredProgram[programCounter] >> 29 & 0b111
        operand = recoveredProgram[programCounter] & 0x1FFFFFFF

        match opcode:
            case 0:
                tape[pointer] = (tape[pointer] + operand) % 256
                programCounter += 1
            case 1:
                tape[pointer] = (tape[pointer] - operand) % 256
                programCounter += 1
            case 2:
                pointer -= operand
                if pointer < 0:
                    print("Error! Pointer attempted to decrease below zero.")
                    exit()
                programCounter += 1
            case 3:
                pointer += operand
                if pointer > 29999:
                    print("Error! Pointer attempted to increase above 29999")
                    exit()
                programCounter += 1
            case 4:
                if tape[pointer] == 0:
                    programCounter = operand
                else:
                    programCounter += 1
            case 5:
                if tape[pointer] != 0:
                    programCounter = operand
                else:
                    programCounter += 1
            case 6:
                stdout.buffer.write(bytes([tape[pointer]]) * operand)
                stdout.buffer.flush()
                programCounter += 1
            case 7:
                for i in range(operand):
                    data = stdin.buffer.read(1)
                    if data:
                        tape[pointer] = data[0]
                    else:
                        tape[pointer] = 0
                programCounter += 1