#!/usr/bin/env python3
import sys
import re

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
      # regex time!
      return (re.findall("\[(\S*)\]", line))

def solve_part_one(path):
  buttons = read_input(path)
  print(buttons)
  depth = 3
  numbers = { i:set() for i in range(depth+1) }
  numbers[0].add(0) # initial value
  for i in range(depth): # 3 button presses at most
    for n in numbers[i]: # compute next depth based on previous one
      newn = n
      for b in buttons:
        if (b == 'oct'):
          if verbose: print(n, [b], "oct")
          newn = int(str(oct(n))[2:])
        elif (b == 'bksp'):
          if verbose: print(n, [b], "bksp")
          if len(str(n)) == 1: newn = 0
          else: newn = int(str(n)[:-1])
        elif b.count('->'):
          (s, d) = b.split('->')
          if verbose: print(n, [b], "replace")
          newn = int(str(n).replace(s, d))
        elif b[0] == '*':
          if verbose: print(n, [b], "multiply")
          newn = n * int(b[1:])
        elif b[0] == '/':
          if verbose: print(n, [b], "divide")
          newn = n // int(b[1:])
        else:
          if verbose: print(n, [b], "append")
          newn = int(str(n) + b)
        
        numbers[i+1].add(newn)
    for i in range(1, depth+1):
      numbers[0] = numbers[0].union(numbers[i])
    res = 0
    for n in numbers[0]:
      res += n
  return res

def solve_part_two(path):
  buttons = read_input(path)
  print(buttons)
  depth = 100 # HANDLE WITH CARE
  numbers = { i:set() for i in range(depth+1) }
  numbers[0].add(0) # initial value
  for i in range(depth): # 3 button presses at most
    for n in numbers[i]: # compute next depth based on previous one
      newn = n
      for b in buttons:
        if (b == 'oct'):
          if verbose: print(n, [b], "oct")
          newn = int(str(oct(n))[2:])
        elif (b == 'bksp'):
          if verbose: print(n, [b], "bksp")
          if len(str(n)) == 1: newn = 0
          else: newn = int(str(n)[:-1])
        elif b.count('->'):
          (s, d) = b.split('->')
          if verbose: print(n, [b], "replace")
          newn = int(str(n).replace(s, d))
        elif b[0] == '*':
          if verbose: print(n, [b], "multiply")
          newn = n * int(b[1:])
        elif b[0] == '/':
          if verbose: print(n, [b], "divide")
          newn = n // int(b[1:])
        else:
          if verbose: print(n, [b], "append")
          newn = int(str(n) + b)
        
        if len(str(newn)) <= 4: numbers[i+1].add(newn)
    for i in range(1, depth+1):
      numbers[0] = numbers[0].union(numbers[i])
    res = 0
    for n in numbers[0]:
      res += n
  return res

# main
(mode, path) = retrieve_args()
print("MODE:", mode, "\nPATH:", path)
print(solve(mode, path))