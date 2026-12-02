#!/usr/bin/env python3
import sys

def usage():
  print("usage: ./dial.py {1|2} <input_path>")

def solve(mode, path):
  return solve_part_one(path) if mode == 1 else solve_part_two(path)

def solve_part_one(path):
  password = 0
  dial = 50
  with open(path, 'r') as input_file:
    for line in input_file:
        lr = line[0]
        nb = (int)(line[1:])

        dial = (dial + (nb if lr == 'R' else -nb)) % 100
        if dial == 0: password += 1
  return password

def solve_part_two(path):
  password = 0
  dial = 50
  with open(path, 'r') as input_file:
    for line in input_file:
        lr = line[0]
        nb = (int)(line[1:])
        for _ in range(nb):
          dial = dial + (1 if lr == 'R' else -1)
          if (dial == -1): dial = 99
          if (dial == 100): dial = 0
          if (dial == 0): password += 1
  return password

if (len(sys.argv) <3):
  usage()
  exit(1)
mode = (int)(sys.argv[1]) # 1 or 2
path = sys.argv[2]
print(solve(mode, path))