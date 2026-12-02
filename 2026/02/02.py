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
      return line
  return ''

def distance(src, dst):
  color = {
    'r': 0, 'o': 1, 'y': 2,
    'g': 3, 'b': 4, 'v': 5,
  }
  map = [
   # r, o, y, g, b, v
    [6, 1, 2, 3, 4, 5], # r
    [5, 6, 1, 2, 3, 4], # o
    [4, 5, 6, 1, 2, 3], # y
    [3, 4, 5, 6, 1, 2], # g
    [2, 3, 4, 5, 6, 1], # b
    [1, 2, 3, 4, 5, 6], # v
  ]
  src_idx = color[src]
  dst_idx = color[dst]
  return map[src_idx][dst_idx]

def solve_part_one(path):
  input_data = read_input(path)
  if verbose: print(input_data)

  dist = 0
  curr = 'r'
  for next in input_data:
    if verbose: print(curr, '->' ,next, ':', distance(curr, next))
    dist += distance(curr, next)
    curr = next
  return dist

def solve_part_two(path):
  input_data = read_input(path)
  # sort the input according to r < v < b < g < y < o
  max_order = ['r','v','b','g','y','o']
  col_occ = {c: 0 for c in max_order}
  if verbose: print(input_data)

  for c in input_data:
    col_occ[c] += 1

  dist = 0
  prev = 'r'
  if verbose: print(prev, ' ', dist, col_occ)
  for c in max_order:
    while((int)(col_occ[c]) > 0):
      dist += 6 if c == prev else distance(prev, c)
      col_occ[c] -= 1
      if verbose: print(prev, c, dist, col_occ)
      prev = c
  return dist

# main
(mode, path) = retrieve_args()
print("MODE:", mode, "\nPATH:", path)
print(solve(mode, path))