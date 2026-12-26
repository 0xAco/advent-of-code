#!/usr/bin/env python3
import sys
from collections import deque

directions = {
  'TOP': 0,
  'RIGHT': 1,
  'BOTTOM': 2,
  'LEFT': 3,
}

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
    robots = []
    region = []
    for i, line in enumerate(input_file):
      if line == '\n':
        robots.append(region)
        region = []
      for j, c in enumerate(line):
        if c == '@': region.append([i, j])
      input_data.append([l for l in line.strip()])
    robots.append(region) # last region
    return input_data, robots

def calculate_neighbors(coords, grid):
  res = []
  for d in directions:
    ni, nj = coords
    match d:
      case 'TOP': ni -= 1
      case 'RIGHT': nj += 1
      case 'BOTTOM': ni += 1
      case 'LEFT': nj -= 1
    if grid[ni][nj] == '#': continue
    res.append([ni, nj])
  return res

def listos(coords):
  return str(coords[0]) + ',' + str(coords[1])

def bfs(grid, src):
  # loop variables
  visited = set()
  strsrc = listos(src)
  queue = deque([src])
  d = {strsrc: 0} # distance of each vertex from src
  while len(queue) > 0:
    u = queue.popleft()
    stru = listos(u)
    print(f"u: {stru} = {grid[u[0]][u[1]]}")
    # for each neighbor v of u
    for v in calculate_neighbors(u, grid):
      strv = listos(v)
      print(f"\tv: {strv} = {grid[v[0]][v[1]]}")
      if strv in visited: continue
      d[strv] = d[stru] +1
      if grid[v[0]][v[1]] == 'S': return d[strv]
      queue.append(v)
    visited.add(stru)
  return -1

def solve_part_one(path):
  input_data, robots = read_input(path)

  for l in input_data:
    print(''.join(l))
  print(f"robots: {robots}")

  res = 1
  for region in robots:
    regsteps = 0
    for robot in region:
      print(f"robot: {input_data[robot[0]][robot[1]]}{robot}")
      steps = bfs(input_data, robot)
      print(f"robot: {robot}, steps: {steps}")
      regsteps += steps
    print(regsteps)
    res *= regsteps
    
  return res

def solve_part_two(path):
  input_data = read_input(path)
  return -1

# main
(mode, path) = retrieve_args()
print("MODE:", mode, "\nPATH:", path)
print("RESULT:", solve(mode, path))