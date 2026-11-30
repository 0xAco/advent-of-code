#!/usr/bin/env python3
import sys

def usage():
  ''' prints a helper line when the command is badly formatted '''
  print("usage: ./template.py {1|2} <input_path>")

def solve(mode, path):
  ''' routes the program to base request or second one '''
  return solve_part_two(path) if mode == 2 else solve_part_one(path)

def read_input(path):
  ''' reads the input file and parses it according to the request '''
  with open('r') as input_file:
    for line in input_file:
      # todo
      # input_data = 
      print(todo)
  return #input_data

def solve_part_one(path):
  return 0

def solve_part_two(path):
  return 0

# main
if (len(sys.argv) <3):
  usage()
  exit(1)

mode = (int)(sys.argv[1]) # 1 or 2
path = sys.argv[2]
print(solve(mode, path))