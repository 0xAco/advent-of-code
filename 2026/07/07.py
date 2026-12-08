#!/usr/bin/env python3
import sys
import re

class Node:
  def __init__(self, d, c=None, l=None, r=None, desc=""):
    self.data = d
    self.coords = c
    self.left = l
    self.right = r
    self.desc = desc

  def __str__(self):
     return f"{self.data}@{'unknown' if self.coords is None else self.coords}, {'None' if self.left is None else self.left}, {'None' if self.right is None else self.right}, {self.desc}"
  def __repr__(self):
    return self.__str__()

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
      splitted = line.strip('\n').split(' ')
      
      data = splitted[0]
      coords = None
      left = None
      right = None
      match splitted[2]:
        case "at": # known coordinates
          coords = [int(n) for n in splitted[3].split(',')]
        case s if re.search(r"\+|-\d+", s): # relative to another point
          left = splitted[4]
        case "between": # between 2 other points
          left = splitted[3]
          right = splitted[5]
        case _:
          print("wrong input format:", splitted[2])
      input_data[data] = Node(data, coords, left, right, splitted[2:])
  return input_data

def dfs(root, input_data):
  # a leaf always knows its coords
  if root.coords: return root.coords
  
  # recusively compute coordinates
  if root.right:
    # compute the middle of 2 points
    (lx, ly) = dfs(input_data[root.left], input_data)
    (rx, ry) = dfs(input_data[root.right], input_data)
    root.coords = [(rx + lx) //2, (ry + ly) //2]
    return root.coords
  else:
    # compute the translation from left side
    (lx, ly) = dfs(input_data[root.left], input_data)
    (dx, dy) = [int(x) for x in root.desc[0].split(',')]
    root.coords = [lx + dx, ly + dy]
    return root.coords


def solve_part_one(path):
  input_data = read_input(path)
  shovel = dfs(input_data['SHOVEL'], input_data)
  print(shovel)
  return f"{shovel[0]},{shovel[1]}"

def solve_part_two(path):
  input_data = read_input(path)
  # target = dfs(input_data['X'], input_data)
  # print(target) # no workey since X relatives have no entry
  return f"{shovel[0]},{shovel[1]}"

# main
(mode, path) = retrieve_args()
print("MODE:", mode, "\nPATH:", path)
print("RESULT:", solve(mode, path))