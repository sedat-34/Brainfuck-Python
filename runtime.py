def runbinary():
    programname = input("Please input the full filename of your Brainfuck binary.\n")
    program = ""

    with open(programname, "rb") as f:
        program = f.read()

    if program == "":
        print(f"File {programname} not found. Is it in the current directory?")
        return