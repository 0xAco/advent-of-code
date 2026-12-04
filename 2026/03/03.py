#!/usr/bin/env python3
import sys

verbose = len(sys.argv) == 4

def usage():
  ''' helper line when the command is badly formatted '''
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
    input_data = [list(line)[:-1] for line in input_file]
  return input_data

def is_inbound(d, i, j):
  return i >= 0 and j >= 0 and i < len(d) and j < len(d[0])

def find_squares(d, tli, tlj):
  nb_squares = 0

  # handle last column + last line
  if tli >= len(d[0]) - 1: return 0
  if tlj >= len(d) - 1: return 0
  
  # find the other top corner
  for j in range(tlj+1, len(d[0])):
    if d[tli][j] == "#":
      length = j - tlj
      if is_inbound(d, tli + length, tlj) and d[tli + length][tlj] == "#" and is_inbound(d, tli + length, j) and d[tli + length][j] == "#":
          nb_squares += 1
  return nb_squares

def find_squares_rotated(d, tli, tlj):
  nb_squares = 0

  # handle first col + last col + last line
  if tlj == 0: return 0
  if tli >= len(d[0]) - 1: return 0
  if tlj >= len(d) - 1: return 0

  # print("top corner:", tli, tlj)

  for i in range(tli+1, len(d)):
    for j in range(tlj+1, len(d[0])):
      if d[i][j] == "#":
        dl = j - tlj
        dh = i - tli
        (bri, brj) = (i +dl,   j -dh)
        (bli, blj) = (bri -dh, brj -dl)
        if is_inbound(d, bri, brj) and d[bri][brj] == "#" and is_inbound(d, bli, blj) and d[bli][blj] == "#":
          nb_squares += 1

  return nb_squares

def solve_part_one(path):
  input_data = read_input(path)

  for line in input_data:
    print(('').join(line))
  
  res = 0
  for i in range(len(input_data)):
    for j in range(len(input_data[i])):
      # try to find # as top-left corner
      if input_data[i][j] == '#': res += find_squares(input_data, i, j)
  return res

def solve_part_two(path):
  input_data = read_input(path)
  res1 = solve_part_one(path)
  res2 = res1
  # calculate only rotated squares
  for i in range(len(input_data)):
    for j in range(len(input_data[i])):
      # try to find # as the top corner
      if input_data[i][j] == '#': res2 += find_squares_rotated(input_data, i, j)
  print("right:", res1, "rotated:", res2-res1)
  return res2

# main
(mode, path) = retrieve_args()
print("MODE:", mode, "\nPATH:", path)
print(solve(mode, path))