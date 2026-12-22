#!/usr/bin/env python3
import sys

verbose = len(sys.argv) == 4

# symbol: price
trace_price = {
  '|': 2,
  '-': 3,
  'F': 5,
  '7': 7,
  'L': 11,
  'J': 13,
}

directions = {
  'TOP': 0,
  'RIGHT': 1,
  'BOTTOM': 2,
  'LEFT': 3,
}
opp_dir = {
  'TOP': 'BOTTOM',
  'RIGHT': 'LEFT',
  'BOTTOM': 'TOP',
  'LEFT': 'RIGHT',
}

# symbol: [T, R, B, L]
trace_open = {
  '|': [1,0,1,0],
  '-': [0,1,0,1],
  'F': [0,1,1,0],
  '7': [0,0,1,1],
  'L': [1,1,0,0],
  'J': [1,0,0,1],
  '#': [0,0,0,0],
  '.': [1,1,1,1],
}

def is_open(symbol, direction, forced=False):
  if forced and symbol == '.': return False
  table = trace_open.get(symbol)
  if table is None: return False
  return bool(table[directions[direction]])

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
    input_data = [list(l.strip()) for l in input_file]
  return input_data

def compute_board(board):
  ''' computes the printing time for the board '''
  res = 0
  for i, line in enumerate(board):
    for j, symbol in enumerate(line):
      price = trace_price.get(symbol)
      if not price: continue
      res += price * (1 + i + j*1000)
  return res

def get_symbol_from(board, coords, direction):
  (i, j) = coords
  ni = i
  nj = j
  match direction:
    case 'TOP': ni -= 1
    case 'RIGHT': nj += 1
    case 'BOTTOM': ni += 1
    case 'LEFT': nj -= 1
  if ni < 0 or ni >= len(board): return '#'
  if nj < 0 or nj >= len(board[0]): return '#'
  return board[ni][nj]

def solve_part_one(path):
  input_data = read_input(path)
  prevcost = -1
  cost = compute_board(input_data)
  # print("initial cost:", cost)
  while (cost != prevcost):
    # print('    0    1    2    3    4    5')
    for i, line in enumerate(input_data):
      # print(i, line)
      for j, trace in enumerate(line):
        if trace == '.': 
          # test neighbors
          opened = ''
          for d in directions:
            neigh = get_symbol_from(input_data, [i, j], d)
            # print(f"{trace}@[{i},{j}], TOP, {neigh} is open towards me? {is_open(neigh, opp_dir['TOP'])}")
            opened += str(int(is_open(neigh, opp_dir[d], True)))
          # print(f"{trace}@[{i},{j}], {opened}")
          match opened: # TRBL
            case '0011': input_data[i][j] = '7'
            case '0101': input_data[i][j] = '-'
            case '0110': input_data[i][j] = 'F'
            case '1001': input_data[i][j] = 'J'
            case '1010': input_data[i][j] = '|'
            case '1100': input_data[i][j] = 'L'
          if input_data[i][j] != '.': continue
          # detect forced traces
          forced = ''
          for d in directions:
            neigh = get_symbol_from(input_data, [i, j], d)
            # print(f"{trace}@[{i},{j}], TOP, {neigh} is open towards me? {is_open(neigh, opp_dir['TOP'])}")
            forced += str(int(is_open(neigh, opp_dir[d])))
          # print(f"{trace}@[{i},{j}], {forced}")
          match forced: # TRBL
            case '0011': input_data[i][j] = '7'
            case '0101': input_data[i][j] = '-'
            case '0110': input_data[i][j] = 'F'
            case '1001': input_data[i][j] = 'J'
            case '1010': input_data[i][j] = '|'
            case '1100': input_data[i][j] = 'L'
    prevcost = cost
    cost = compute_board(input_data)
    # print(f"cost: {cost}, prevcost: {prevcost}")
  
  for l in input_data:
    print(''.join(l))
  print(cost)
  return cost

def solve_part_two(path):
  input_data = read_input(path)
  return -1

# main
(mode, path) = retrieve_args()
print("MODE:", mode, "\nPATH:", path)
printtime = solve(mode, path)
print("RESULT:", printtime)

# sample2 print time = 1853455