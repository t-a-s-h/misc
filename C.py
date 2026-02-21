def thing():
  n = 2315
  div = 44
  lst = []
  for x in range(1, 10):
    for y in range(0, 10):
      num = x * 100000 + n * 10 + y
      if (num % div == 0):
        lst.append([x,y,num])
  return lst, len(lst)

def thing2():
  lst = []
  goodcount = 0
  for n in range(0, 200):
    if n % 23 == 0 and (n // 10 + 7 * (n % 10)) % 23 == 0:
      lst.append(['good',n])
      goodcount += 1
    elif n % 23 == 0 and (n // 10 + 7 * (n % 10)) % 23:
      lst.append(['bad',n])
  return goodcount,lst

def thing3():
  num = 4000
  count = 0
  p = 2
  q = 5
  while(num % 5 == 0):
    print(num)
    num *= p
    num //= q
    count += 1
  num = 4000
  while(num % 2 == 0):
    print(num)
    num //= p
    num *= q
    count += 1
  return count

def thing4(n):
  factors = 0
  for num in range(1, n + 1):
    if num % 5 == 0:
      print(num)
      while(num % 5 == 0):
          num //= 5
          factors += 1
  return factors

def thingfour():
  return thing4(250) - thing4(100) - thing4(50)

def inlst(lst,x):
  for item in lst:
    if x == item: return True
  return False

def thingfive():
  lst = []
  def thing5(x1,y1,x2,y2):
    rise = y2 - y1
    run = x2 - x1
    b = y1 - rise * x1 // run
    for x in range(x1, x2 + 1):
      y = x * rise
      if (y / run) % 1 == 0: 
        y //= run
        y += b
        if not (y1 <= y and y <= y2 or y2 <= y and y <= y1 ): break
        if not inlst(lst,[x,y]): lst.append([x,y])
    return lst
  thing5(2,1,15,53)
  thing5(2,1,54,27)
  thing5(15,53,54,27)
  return len(lst),lst

def factorial(n):
  i = n - 1
  while(i >= 1):
    n *= i
    i -= 1
  return n

def thing6():
  num = 1
  def thing(num):
    for i in range(1,13):
      if num % i: return False
    return True
  while(not thing(num)):
    num += 1
  return num

def factor(n):
  i = 1
  lst = []
  while(i<= n):
    if n % i == 0: lst.append(i)
    i += 1
  return lst,len(lst)

def inlst1(lst,x):
  for item in lst:
    if x == item[0]: return True
  return False

def thing1():
  lst = []
  a = 0
  for q in range(0,7):
    for d in range(0,9):
      a = 25 * q + 10 * d
      if a and not(inlst(lst, a)):
        lst.append(a)
  lst.sort
  return len(lst),lst
