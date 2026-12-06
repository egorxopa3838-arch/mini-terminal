#!/usr/bin/env python3
# ter.py — mini terminal by Egor
# Run: python ter.py

import os
import subprocess
from datetime import datetime

VERSION = "1.0"

BANNER = r"""
  _____ _____ _____ _____
 | ____|_   _|_   _| ____|
 |  _|   | |   | | |  _|
 | |___  | |   | | | |___
 |_____| |_|   |_| |_____|
   mini terminal v{v}
""".format(v=VERSION)

HELP = """
Available commands:
  help          — show this help
  hello         — say hello
  ls [path]     — list files in a folder
  cat <file>    — show file contents
  echo <text>   — print text
  date          — date and time
  whoami        — who you are in the system
  calc <expr>   — calculator, e.g.: calc 2+2*10
  mkdir <name>  — create a folder
  rm <file>     — delete a file (careful!)
  clear         — clear the screen
  exit          — quit the terminal
Everything else is passed to the system shell (bash).
"""

YELLOW = "\033[93m"
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"

user = os.environ.get("USER", "egor")

def cmd_ls(args):
    path = args[0] if args else "."
    try:
        items = os.listdir(path)
        if not items:
            print("(empty)")
        for name in items:
            if os.path.isdir(os.path.join(path, name)):
                print(YELLOW + name + "/" + RESET)
            else:
                print(name)
    except Exception as e:
        print(RED + "Error: " + str(e) + RESET)

def cmd_cat(args):
    if not args:
        print(RED + "Usage: cat <file>" + RESET)
        return
    try:
        with open(args[0], encoding="utf-8", errors="replace") as f:
            print(f.read())
    except Exception as e:
        print(RED + "Error: " + str(e) + RESET)

def cmd_calc(args):
    expr = "".join(args)
    if not expr:
        print(RED + "Usage: calc 2+2" + RESET)
        return
    allowed = "0123456789+-*/(). %"
    if any(ch not in allowed for ch in expr):
        print(RED + "Numbers and + - * / ( ) only" + RESET)
        return
    try:
        print("= " + str(eval(expr)))
    except Exception:
        print(RED + "Could not calculate :(" + RESET)

def cmd_mkdir(args):
    if not args:
        print(RED + "Usage: mkdir <name>" + RESET)
        return
    try:
        os.makedirs(args[0], exist_ok=True)
        print(GREEN + "Folder created: " + args[0] + RESET)
    except Exception as e:
        print(RED + "Error: " + str(e) + RESET)

def cmd_rm(args):
    if not args:
        print(RED + "Usage: rm <file>" + RESET)
        return
    try:
        os.remove(args[0])
        print(GREEN + "Deleted: " + args[0] + RESET)
    except Exception as e:
        print(RED + "Error: " + str(e) + RESET)

def cmd_system(args):
    try:
        result = subprocess.run(args, capture_output=True, text=True)
        if result.stdout:
            print(result.stdout.rstrip())
        if result.stderr:
            print(RED + result.stderr.rstrip() + RESET)
    except FileNotFoundError:
        print(RED + "Command not found: " + args[0] + RESET)

def main():
    print(BANNER)
    print("Type help to see the commands.\n")
    while True:
        try:
            line = input(GREEN + user + "@ter:~$ " + RESET).strip()
        except (KeyboardInterrupt, EOFError):
            print("\nBye!")
            break
        if not line:
            continue
        parts = line.split()
        cmd, args = parts[0].lower(), parts[1:]

        if cmd in ("exit", "quit"):
            print("Bye!")
            break
        elif cmd == "help":
            print(HELP)
        elif cmd == "hello":
            print("Hello, " + user + "! 👋")
        elif cmd == "ls":
            cmd_ls(args)
        elif cmd == "cat":
            cmd_cat(args)
        elif cmd == "echo":
            print(" ".join(args))
        elif cmd == "date":
            print(datetime.now().strftime("%d.%m.%Y %H:%M:%S"))
        elif cmd == "whoami":
            print(user)
        elif cmd == "calc":
            cmd_calc(args)
        elif cmd == "mkdir":
            cmd_mkdir(args)
        elif cmd == "rm":
            cmd_rm(args)
        elif cmd == "clear":
            print("\033[2J\033[H", end="")
        else:
            cmd_system(parts)

if __name__ == "__main__":
    main()
