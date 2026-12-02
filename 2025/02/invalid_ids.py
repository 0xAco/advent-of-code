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
        for line in input_file:
            input_data = [tuple(map(int, pair.split('-'))) for pair in line.split(',')]
    return input_data

def is_repeated_one(n):
  strn = str(n)
  if len(strn) % 2 == 1:
    # odd numbers
    return False
  else:
    # patterns are of length strn/2
    halfs = strn[0:int(len(strn)/2)]
    halfe = strn[int(len(strn)/2):len(strn)]
    return halfs == halfe

def is_repeated_two(n):
  strn = str(n)
  patterns = [strn[0:i] for i in range(1, int(len(strn)/2)+1)]
  for pat in patterns:
    skippattern = False
    if len(strn) % len(pat) > 0: continue
    for i in range(1, (int)(len(strn)/len(pat))):
      start = i * len(pat)
      end = start + len(pat)
      if strn[start:end] != pat:
        skippattern = True
        break
    if skippattern: continue
    return True
  return False

def solve_part_one(path):
  input_data = read_input(path)
  res = 0
  for (l, h) in input_data:
    lstr, hstr = str(l), str(h)
    for i in range (l, h+1):
        res += i if is_repeated_one(i) else 0
  return res

def solve_part_two(path):
  input_data = read_input(path)
  res = 0
  for (l, h) in input_data:
    lstr, hstr = str(l), str(h)
    for i in range (l, h+1):
        res += i if is_repeated_two(i) else 0
  return res

# main
(mode, path) = retrieve_args()
print("MODE:", mode, "\nPATH:", path)
print(solve(mode, path))