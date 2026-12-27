def compilebf():
    programname = input("Please input the full filename of your Brainfuck script.\n")
    program = ""

    with open(programname, "r") as f:
        program = f.read()

    if program == "":
        print(f"File {programname} not found. Is it in the current directory?")
        return
    
    for index, value in enumerate(program):
        print("Unfinished feature, sorry!")