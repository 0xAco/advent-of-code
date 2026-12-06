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

def deg(graph, u):
  return len(graph[u])

def build_grid(graph, dim, root):
  res = []
  coords = {}
  # first row
  fst = [root]
  visited = set([root])
  if root == 1 or root == 2 or root == 3 or root == 2026:
    coords[root] = [0, 0]
  for j in range(dim - 1):
    for u in graph[fst[j]]:
      if len(graph[u]) < 4 and u not in visited:
        fst.append(u)
        visited.add(u)
        if u == 1 or u == 2 or u == 3 or u == 2026:
          coords[u] = [0, j]
        if len(graph[u]) == 2:
          res.append(fst)
        break
  # middle rows
  for i in range(1, dim):
    line = []
    for j in range(dim): # compute the row
      # first element of the line
      if j == 0:
        for u in graph[res[i-1][0]]:
          if deg(graph, u) <= 3 and u not in visited:
            line.append(u)
            visited.add(u)
            if u == 1 or u == 2 or u == 3 or u == 2026:
              coords[u] = [i, j]
            break
      else:
        for u in graph[line[j-1]]: # find the neighbor
          if u in graph[res[i-1][j]] and u not in visited: # neighbor of both prev col and prev row
            line.append(u)
            visited.add(u)
            if u == 1 or u == 2 or u == 3 or u == 2026:
              coords[u] = [i, j]
            break
    res.append(line)
  return res, coords

def rotate_grid(grid, dim, coords):
  newg = [list(row)[::-1] for row in zip(*grid)]
  newc = { value: (dim - 1 - y, x) for value, (x, y) in coords.items() }
  return newg, newc

def reflect_grid(grid, dim, coords):
  newg = [row[::-1] for row in grid]
  newc = { value: (-x, y) for value, (x, y) in coords.items() }
  return newg, newc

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
  degrees = {}
  corners = []
  # find corners
  for k, v in input_data.items():
    degrees.setdefault(len(v), 0)
    degrees[len(v)] += 1
    if len(v) == 2: corners.append(k)
  dim = degrees[3] // 4 + 2 # 4 edges, then add the 2 corners
  print(degrees, "dimension:", dim)
  
  grid, coords = build_grid(input_data, dim, corners[0])

  for i in range(2): # x, y -> -x,y
    grid, coords = reflect_grid(grid, dim, coords)
    for j in range(4): # x, y -> -y, x
      grid, coords = rotate_grid(grid, dim, coords)
      # 1 [47, 30]
      # 2 [29, 59]
      # 3 [56, 35]
      exp12 = [29 - 47, 59 - 30]
      exp13 = [56 - 47, 35 - 30]
      vec12 = [coords[2][0] - coords[1][0], coords[2][1] - coords[1][1]]
      vec13 = [coords[3][0] - coords[1][0], coords[3][1] - coords[1][1]]
      if exp12 == vec12 and exp13 == vec13:
        print("found good orientation")
        ans = [coords[2026][0] - coords[1][0] + 47, coords[2026][1] - coords[1][1] + 30]
        return str(ans[0]) + "," + str(ans[1])

  return -1

# main
(mode, path) = retrieve_args()
print("MODE:", mode, "\nPATH:", path)
print("RESULT:", solve(mode, path))