#!/usr/bin/env python3
import os
import random
import time

width, _ = os.get_terminal_size()
if width > 80:
    width = 80

blocks = [0x2200, 0x25a0, 0x2190, 0x2700, 0x2580, 0x1FB00, 0x4DC0, 0x2300, 0x2000, 0x0100, 0x2100, 0x2A00, 0x10080, 0x10400, 0x10600]

def encode_right(msg):
    out = ""
    offset = 0
    for c in msg:
        offset += ord(c)
        offset %= 128
        out += chr(offset + random.choice(blocks))
    return out

def print_left(msg):
    msg = "> " + msg
    print(msg)

def print_right(msg):
    msg = encode_right(msg)
    msg += " <"
    padding = width - len(msg)
    print(" " * padding, end='')
    for c in msg:
        print(c, end="", flush=True)
        time.sleep(0.1)
    print()
    # print(msg)

def main():
    msg = "Hello?"
    while len(msg) > 0:
        msg = input("> ")
        if len(msg) == 0:
            break
        msg += ' ' * random.randint(0, 10)
        msg = msg[:max(len(msg)-random.randint(0,10), 1)]
        if len(msg) > 80:
            msg = msg[:int(80*random.random())+1]
        # print_left(msg)
        print_right(msg)

if __name__ == "__main__":
    main()
