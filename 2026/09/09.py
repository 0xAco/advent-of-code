#!/usr/bin/env python3
import sys

verbose = len(sys.argv) == 4

# symbol: price
trace_price = {
  '|': 2,
  '-': 3,
  'F': 5,
  '7': 7,
  'L': 11,
  'J': 12,
}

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
    input_data = [list(l.strip()) for l in input_file]
  return input_data

def solve_part_one(path):
  input_data = read_input(path)
  print('    0    1    2    3    4    5')
  for i, l in enumerate(input_data):
    print(i, l)
    if i == 0: # first line
      for j, c in enumerate(l):
        if j == 0: l[j] = 'F'
        elif j == len(l)-1: l[j] = '7'
        else:
          if l[j-1] == '#': l[j] = 'F'
          if l[j+1] == '#': l[j] = '7'
          if l[j-1] == '-' or l[j-1] == 'F': # can be - or 7
            if l[j+1] == '7': l[j] = '-'
          if l[j+1] == '-' or l[j+1] == '7': # can be - or F
            if l[j+1] == 'F': l[j] = '-'
    elif i == len(input_data)-1: # last line
      for j, c in enumerate(l):
        if j == 0: l[j] = 'L'
        elif j == len(l)-1: l[j] = 'J'
        else:
          if l[j-1] == '#': l[j] = 'L'
          if l[j+1] == '#': l[j] = 'J'
          if l[j-1] == '-' or l[j-1] == 'L': # can be - or J
            if l[j+1] == 'J': l[j] = '-'
          if l[j+1] == '-' or l[j+1] == 'J': # can be - or L
            if l[j+1] == 'L': l[j] = '-'
    else: # every middle line
      pass
  print(input_data)
  return -1

def solve_part_two(path):
  input_data = read_input(path)
  return -1

# main
(mode, path) = retrieve_args()
print("MODE:", mode, "\nPATH:", path)
print("RESULT:", solve(mode, path))