
def append(num: int):
  
  def func(digital: int):
    return digital * 10 + num if digital > 0 else num
  
  return func


def multi(num: int):
  
  def func(digital: int):
    return digital * num
  
  return func


def div(num: int):
  
  def func(digital: int):
    return digital // num
  
  return func


def change(a, b):
  
  def func(digital: int):
    return int(str(digital).replace(a, b))
  
  return func


def oct_op():
  
  def func(digital: int):
    return int(oct(digital).removeprefix("0o"))
  
  return func


def bksp_op():
  
  def func(digital: int):
    return digital // 10
  
  return func