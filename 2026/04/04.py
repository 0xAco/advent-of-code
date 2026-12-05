#!/usr/bin/env python3
import sys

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
    return [list(line.strip('\n')) for line in input_file]

def fit_check(arr):
  target = arr[0]
  for color in arr:
    # wildcard
    if color == '?': continue
    # update target
    if target == '?':
      target = color
      continue
    # check target matches color
    if target != color: return False
  return True

def wrap(seq, size):
  wrapped = [[] for _ in range(size)]
  for i in range(len(seq)):
    wrapped[i % size].append(seq[i])
  return wrapped

def minimize(seq):
  ''' 
    try to find the smallest pattern
    wrap the line after pattern length from 1 until every letters correspond
  '''
  
  if fit_check(seq): return 1

  patl = 1
  battery = []
  while(True):
    break_flag = False
    patl += 1
    if patl > 1:
      battery = wrap(seq, patl)
    for col in battery:
      if not fit_check(col):
        break_flag = True
        break
    if break_flag: continue
    return patl
  res = len(seq)
  print(seq, len(seq))
  return res

def solve_part_one(path):
  input_data = read_input(path)
  res = 0
  for seq in input_data:
    res += minimize(seq)
  return res

def solve_part_two(path):
  with open(path, 'r') as input_file:
    barcode = ''.join(line.strip('\n') for line in input_file)
  return minimize(barcode)

# main
(mode, path) = retrieve_args()
print("MODE:", mode, "\nPATH:", path)
print(solve(mode, path))