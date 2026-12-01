#!/usr/bin/env python3
import sys

verbose = False

def usage():
  ''' prints a helper line when the command is badly formatted '''
  print("usage: ./template.py {1|2} <input_path>")

def retrieve_args(argv):
  ''' retrieves mode (1 or 2) and path (input file) '''
  mode = 1
  path = ''
  
  if (len(sys.argv) <2):
    usage()
    exit(1)
  elif (len(sys.argv) == 2):
    path = sys.argv[1]
  elif (len(sys.argv) == 3):
    mode = (int)(sys.argv[1]) # 1 or 2
    path = sys.argv[2]
  elif (len(sys.argv) == 4):
    mode = (int)(sys.argv[1]) # 1 or 2
    path = sys.argv[2]
    verbose = True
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
    input_data = {}
    for line in input_file:
      n = (int)(line)
      i = input_data.get(n)
      input_data[n] = i+1 if not (i is None) else 0
  return input_data

def solve_part_one(path):
  input_data = read_input(path)
  # sort descending order based on value
  desc = {k: v for k, v in sorted(input_data.items(), key=lambda item: item[1], reverse=True)}
  if verbose: print(desc)
  i = 0
  res = 1
  for k, v in desc.items():
    res = res * k
    i = i + 1
    if i >= 3: break
  return res

def solve_part_two(path):
  input_data = read_input(path)
  # sort descending order based on value
  desc = {k: v for k, v in sorted(input_data.items(), key=lambda item: item[1])}
  if verbose: print(desc)
  i = 0
  res = 1
  for k, v in desc.items():
    res = res * k
    i = i + 1
    if i >= 3: break
  return res

# main
(mode, path) = retrieve_args(sys.argv)
print("MODE:", mode, "\nPATH:", path)
print(solve(mode, path))