import random
import requests
from random import randint
from math import gcd,ceil
API_URL = 'http://harpoon1.sabanciuniv.edu:9999'
my_id = 27979

def egcd(a, b):
    x,y, u,v = 0,1, 1,0
    while a != 0:
        q, r = b//a, b%a
        m, n = x-u*q, y-v*q
        b,a, x,y, u,v = a,r, u,v, m,n
    gcd = b
    return gcd, x, y

def modinv(a, m):
    gcd, x, y = egcd(a, m)
    if gcd != 1:
        return None  # modular inverse does not exist
    else:
        return x % m
def RSA_Oracle_Get():
  response = requests.get('{}/{}/{}'.format(API_URL, "RSA_Oracle", my_id)) 	
  c, N, e = 0,0,0 
  if response.ok:	
    res = response.json()
    print(res)
    return res['c'], res['N'], res['e']
  else:
    print(response.json())

def RSA_Oracle_Query(c_):
  response = requests.get('{}/{}/{}/{}'.format(API_URL, "RSA_Oracle_Query", my_id, c_)) 
  print(response.json())
  m_= ""
  if response.ok:	m_ = (response.json()['m_'])
  else: print(response)
  return m_

def RSA_Oracle_Checker(m):
  response = requests.put('{}/{}/{}/{}'.format(API_URL, "RSA_Oracle_Checker", my_id, m))
  print(response.json())

## THIS IS ONLY AN EMPTY CLIENT CODE, YOU HAVE TO EXTRACT M
## THEN CHECK IT USING THE CHECKING ORACLE.

c, N, e = RSA_Oracle_Get()

c_ = ((pow(2, e, N) * c) % N)

m_ = RSA_Oracle_Query(c_)   

m = (m_ //2).to_bytes(( m_.bit_length() +7 ) // 8, byteorder='big')
m = m.decode('utf-8') 

RSA_Oracle_Checker(m_) 


m = RSA_Oracle_Query(c)

RSA_Oracle_Checker(m) ## m should be a string

while True:
  CHOSEN_M = randint(2,N)
  if gcd(CHOSEN_M,N) == 1:
    INV_CHOSEN_M = modinv(CHOSEN_M, N)
    break

CHOSEN_C = pow(CHOSEN_M,e,N)
CHOSEN_D = RSA_Oracle_Query(CHOSEN_C*c)

M = (CHOSEN_D*INV_CHOSEN_M)%N
byte_result = M.to_bytes(ceil(M.bit_length()/8), byteorder='big')
message = byte_result.decode()
print(f"The message is \"{message}\"\nChecking from server:")
RSA_Oracle_Checker(message)