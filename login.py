
def read_lines():
    with open("data.txt") as file:
        for line in file:
            yield line.strip()


for line in read_lines():
    print(line, end="")