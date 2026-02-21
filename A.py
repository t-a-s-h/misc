import math

def f(x):
  y = 10-x
  return x*x + (x*y)**(1/2) + y*y - 71.168

def fprime(x):
  return 4*x + (5 - x) / (10*x - x*x) - 20

def g(x):
  return 100000*(x-1)**2*(1/(x-0.97)**4 + 1/(x-1.03)**4)

def gp(x):
  return 100000 * (x - 1)**2 * (-4 / (x - 0.97)**5 - 4 / (x - 1.03)**5) + 100000 * (x-1) * 2 * (1 / (x - 0.97)**4 + 1 / (x - 1.03)**4)

def h(x):
  return  (x-1)**5 * math.exp(x)

def hp(x):
  return math.exp(x)*(x - 1)**4 * (x + 4)

def k(x):
  return (x - 1)**2 * math.exp(x)

def kp(x):
  return math.exp(x) * (x - 1) * (x + 1)

def kpp(x):
  return math.exp(x) * (x**2 + 2 * x - 1)

def bisection(a, b, t, f):
  count = 0
  while abs(b-a) > t:
    count += 1
    c = (a + b) / 2
    if f(a)*f(c) <= 0:
      b = c
    else:
      a = c
  x = (a + b) / 2
  return x, count

def Newtons(x0, t, g, gp):
  x=[x0]
  i = 0
  reason = ''
  while True:
    i += 1
    if gp(x[i-1]) == 0: return 'oh no',i
    else:
      x.append(x[i-1] - g(x[i-1]) / gp(x[i-1]))
    if abs(x[i] - x[i-1]) < t:
      reason = 'xi-xi-1' 
    elif abs(g(x[i])) < t:
      reason = 'f(x)'
    elif i >= 50: 
      reason = 'i'
    else: continue
    break
    print(abs(x[i] - x[i-1]))
  print(' i: %d; x[i]: %.12f; |x[i]-x[i-1]|: %.12f; reason: %s' %(i, x[i], abs(x[i] - x[i-1]), reason))
  return x[i]

def Newtons2(x0, t, g, gp, gpp):
  x = x0
  i = 0
  while True:
    i += 1
    if gp(x0) == 0: return 'oh no'
    else:
      x = (x0 - gp(x0) * g(x0) / (gp(x0)**2 - gpp(x0) * g(x0)))
    if abs(x- x0) < t:
      break
    x0 = x
  print(i)
  return x



