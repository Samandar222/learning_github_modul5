
def read_lines():
    with open("data.txt") as file:
        for line in file:
            yield line.strip()

