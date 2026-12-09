#!/usr/bin/env python3
import sys

verbose = len(sys.argv) == 4

class Password:
  def __init__(self, seed, pwdstart, pwdlength):
    self.seed = seed
    self.pwdstart = pwdstart
    self.pwdlength = pwdlength
    self.string = seed
    self.length = len(seed)
    self.step = 0

  def find_password(self):
    while (self.length < self.pwdstart-1 + self.pwdlength):
      self = self.make_step()
    print(self)
    return self.string[self.pwdstart-1:self.pwdstart-1 + self.pwdlength]

  def make_step(self):
    self.step += 1
    self.length += self.step
    offset = self.step-1
    self.string += self.string[offset:offset + self.step][::-1]
    return self

  def __str__(self):
     return f"{self.seed},{self.pwdstart},{self.pwdlength}\nstep: {self.step}, length: {self.length}\n{self.string}"
  def __repr__(self):
    return self.__str__()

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
      l = line.strip('\n').split(': ')
      match l[0]:
        case 'Seed': input_data['seed'] = l[1]
        case 'Password start': input_data['start'] = int(l[1])
        case 'Password length': input_data['length'] = int(l[1])
  return input_data

def solve_part_one(path):
  input_data = read_input(path)
  password = Password(input_data['seed'], input_data['start'], input_data['length'])
  # print(password.make_step().make_step().make_step())
  return password.find_password()

def solve_part_two(path):
  input_data = read_input(path)
  password = Password(input_data['seed'], input_data['start'], input_data['length'])
  # print(password.make_step().make_step().make_step())
  return password.find_password()

# main
(mode, path) = retrieve_args()
print("MODE:", mode, "\nPATH:", path)
print("RESULT:", solve(mode, path))