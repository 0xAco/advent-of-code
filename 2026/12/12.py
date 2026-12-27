#!/usr/bin/env python3
import sys

verbose = len(sys.argv) == 4

class Quadrant:
  def __init__(self, key, rec, mun):
    self.key = key
    self.rec = rec
    self.mun = mun
  
  def __str__(self):
    res = f"room {self.key}"
    for i in range(self.rec):
      res += '\n' + ''.join(self.rec[i]) + ' ' + ''.join(self.mun[i])
    return res
  def __repr__(self):
    return __str__(self)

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
    input_data = {}
    for line in input_file:
      # todo
      print(line, end="")
  return input_data

def solve_part_one(path):
  input_data = read_input(path)
  return -1

def solve_part_two(path):
  input_data = read_input(path)
  return -1

# main
(mode, path) = retrieve_args()
print("MODE:", mode, "\nPATH:", path)
print("RESULT:", solve(mode, path))