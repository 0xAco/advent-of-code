#!/usr/bin/env python3
import sys

class Instruction:
  def __init__(self, op, val, cond=None):
    self.op = op
    self.val = int(val)
    self.cond = cond
  
  def evaluate(self, acc):
    # evaluate condition first
    if self.cond:
      sign, thresh = self.cond.split()
      if sign == '<':
        if acc > int(thresh): return acc
      else:
        if acc < int(thresh): return acc

    # apply the instruction
    if self.op == '+':
      return acc + self.val
    else:
      return self.val - acc
  
  def __str__(self):
    return f"Instruction({self.op}, {self.val}{', cond: ' + self.cond if self.cond else ''})"
  def __repr__(self):
    return ___str___(self)

verbose = len(sys.argv) == 4

def usage():
  ''' prints a helper line when the command is badly formatted '''
  print("usage: ./template.py {1|2} <input_path>")

def retrieve_args():
  ''' retrieves mode (1 or 2) and path (input file) '''
  mode = 1
  path = ''
  
  if (len(sys.argv) <2):
    usage()
    exit(1)
  elif (len(sys.argv) == 2):
    path = sys.argv[1]
  elif (len(sys.argv) == 3 or len(sys.argv) == 4):
    mode = (int)(sys.argv[1]) # 1 or 2
    path = sys.argv[2]
  else:
    usage()
    exit(1)
  
  return (mode, path)

def solve(mode, path):
  ''' routes the program to base request or second one '''
  return solve_part_two(path) if mode == 2 else solve_part_one(path)

def read_input(path):
  ''' reads the input file and parses it according to the request '''
  with open(path, 'r') as input_file:
    input_data = []
    for line in input_file:
      inst = line.strip().strip('acc = ').split(' if acc ')
      op, val = '', 0
      base = inst[0].split()
      cond = inst[1] if len(inst) > 1 else None
      if base[0] == '+': # acc = acc + val
        op = '+'
        val = base[1]
      else: # acc = val - acc
        op = '-'
        val = base[0]
      print(op, val, cond)
      input_data.append(Instruction(op, val, cond))
  return input_data

def solve_part_one(path):
  input_data = read_input(path)
  acc = 2026
  print(acc)
  for step in input_data:
    acc = step.evaluate(acc)
    print(step, acc)
  return acc

def solve_part_two(path):
  input_data = read_input(path)
  return -1

# main
(mode, path) = retrieve_args()
print("MODE:", mode, "\nPATH:", path)
print("RESULT:", solve(mode, path))

# sample result: 3545