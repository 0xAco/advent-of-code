#!/usr/bin/env python3
import sys
from collections import deque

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
    input_data = {}
    for line in input_file:
      (src, dst) = line[:-1].split('-')
      for lid in dst.split(','):
        input_data.setdefault(int(src), set()).add(int(lid))
        input_data.setdefault(int(lid), set()).add(int(src))
  return input_data

def bfs(graph: dict(), src: int):
  res = { 0: set([src]) } # vertices for each distance

  # loop variables
  visited = set()
  queue = deque([src])
  d = {src: 0} # distance of each vertex from src
  while len(queue) > 0:
    u = queue.popleft()
    if u in visited: continue
    # for each neighbor v of u
    for v in graph[u]:
      if v in visited: continue
      d[v] = d[u] +1
      res.setdefault(d[v], set()).add(v)
      queue.append(v)
    visited.add(u)
  return res

def solve_part_one(path):
  input_data = read_input(path)
  degrees = {}
  corners = []
  # find corners
  for k, v in input_data.items():
    degrees.setdefault(len(v), 0)
    degrees[len(v)] += 1
    if len(v) == 2: corners.append(k)
  print(degrees)

  # intersect every distance for every bfs
  res = bfs(input_data, corners[0])
  for c in corners:
    if c == corners[0]: continue
    for k, v in bfs(input_data, c).items():
      res[k] = res[k].intersection(v)

  for v in res.values():
    if len(v) != 0: return int(v.pop())
  return -1

def solve_part_two(path):
  input_data = read_input(path)
  return -1

# main
(mode, path) = retrieve_args()
print("MODE:", mode, "\nPATH:", path)
print("RESULT:", solve(mode, path))