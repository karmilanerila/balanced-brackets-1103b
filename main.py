import os
import re

BRACKETS = re.compile(rb"[()\[\]{}]")
MATCH = {41: 40, 93: 91, 125: 123}


def balanced(line):
    stack = bytearray()
    for token in BRACKETS.findall(line):
        byte = token[0]
        if byte in MATCH:
            if not stack or stack[-1] != MATCH[byte]:
                return False
            stack.pop()
        else:
            stack.append(byte)
    return not stack


def solve(data):
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        lines.pop()
    return b"\n".join(b"true" if balanced(line) else b"false" for line in lines) + b"\n"


def main():
    inputs = sorted(name for name in os.listdir("/input") if name.endswith(".in"))
    os.makedirs("/output", exist_ok=True)
    for name in inputs:
        with open(os.path.join("/input", name), "rb") as source:
            answer = solve(source.read())
        with open(os.path.join("/output", name[:-3] + ".out"), "wb") as target:
            target.write(answer)


if __name__ == "__main__":
    main()
