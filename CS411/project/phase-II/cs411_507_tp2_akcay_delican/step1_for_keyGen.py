import math
import time
import random
import sympy
import warnings
from random import randint, seed
import sys
from ecpy.curves import Curve,Point
from Crypto.Hash import SHA3_256, HMAC, SHA256
import requests
from Crypto.Cipher import AES
from Crypto import Random
from Crypto.Util.Padding import pad
from Crypto.Util.Padding import unpad
import random
import re
import json

API_URL = 'http://harpoon1.sabanciuniv.edu:9999'

def IKRegReq(h,s,x,y):
    mes = {'ID':stuID, 'H': h, 'S': s, 'IKPUB.X': x, 'IKPUB.Y': y}
    print("Sending message is: ", mes)
    response = requests.put('{}/{}'.format(API_URL, "IKRegReq"), json = mes)		
    print(response.json())

def IKRegVerify(code):
    mes = {'ID':stuID, 'CODE': code}
    print("Sending message is: ", mes)
    response = requests.put('{}/{}'.format(API_URL, "IKRegVerif"), json = mes)
    if((response.ok) == False): raise Exception(response.json())
    else:
        print(response.json())
        f = open('ikey.txt', 'w')
        f.write(str(IKey_Pr))
        f.close()

def SPKReg(h,s,x,y):
    mes = {'ID':stuID, 'H': h, 'S': s, 'SPKPUB.X': x, 'SPKPUB.Y': y}
    print("Sending message is: ", mes)
    response = requests.put('{}/{}'.format(API_URL, "SPKReg"), json = mes)
    print(response.json())	

def OTKReg(keyID,x,y,hmac):
    mes = {'ID':stuID, 'KEYID': keyID, 'OTKI.X': x, 'OTKI.Y': y, 'HMACI': hmac}
    print("Sending message is: ", mes)
    response = requests.put('{}/{}'.format(API_URL, "OTKReg"), json = mes)		
    print(response.json())
    if((response.ok) == False): return False
    else: return True


def ResetIK(rcode):
    mes = {'ID':stuID, 'RCODE': rcode}
    print("Sending message is: ", mes)
    response = requests.delete('{}/{}'.format(API_URL, "ResetIK"), json = mes)		
    print(response.json())
    if((response.ok) == False): return False
    else: return True

def ResetSPK(h,s):
    mes = {'ID':stuID, 'H': h, 'S': s}
    print("Sending message is: ", mes)
    response = requests.delete('{}/{}'.format(API_URL, "ResetSPK"), json = mes)		
    print(response.json())
    if((response.ok) == False): return False
    else: return True


def ResetOTK(h,s):
    mes = {'ID':stuID, 'H': h, 'S': s}
    print("Sending message is: ", mes)
    response = requests.delete('{}/{}'.format(API_URL, "ResetOTK"), json = mes)
    print(response.json())

def GenerateKey(P, n):
    S_a = random.randint(1, n-2)     # Picking secret key
    Q_a = S_a * P    # Generating public key
    return S_a, Q_a     

def GenerateSignature(P, n, S_a, m_bytes):
    k = Random.new().read(int(math.log(n,2)))
    k = int.from_bytes(k, byteorder='big')%n
    R = k*P
    r = R.x % n
    r_bytes = bytes(r)

    hash_obj = SHA3_256.new(r_bytes + m_bytes)
    h = int(hash_obj.hexdigest(),base=16) % n
    s = (k - S_a * h) % n
    
    return h, s

def VerifySignature(P, n, s, h, Q_a, m_bytes):
    V = s*P + h*Q_a
    v = V.x % n
    v_bytes = bytes(v)

    hash_obj = SHA3_256.new(v_bytes + m_bytes)
    h_v = int(hash_obj.hexdigest(),base=16) % n
    if h_v == h:
        print("Signature verified")
        return 1
    print("Not verified")
    return 0   

def bytes(message):
    return message.to_bytes((message.bit_length() + 7) // 8, byteorder='big')




E = Curve.get_curve('secp256k1')
n = E.order
p = E.field
P = E.generator
a = E.a
b = E.b

stuID = 27979
m = stuID
m_bytes = bytes(m)


IKey_Ser = Point(int("0x1d42d0b0e55ccba0dd86df9f32f44c4efd7cbcdbbb7f36fd38b2ca680ab126e9",base=16),int("0xce091928fa3738dc18f529bf269ade830eeb78672244fd2bdfbadcb26c4894ff",base=16),E)


IKey_Pr , IKey_Pub = GenerateKey(P, n)

print("Identitiy Key is created")
print("IKey is a long term key and shouldn't be changed and private part should be kept secret. But this is a sample run, so here is my private IKey:", IKey_Pr)
print("My ID number is:", m)
print("Converted my ID to bytes in order to sign it: ",m_bytes)

print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

print("Signature of my ID number is:")
h_ID, s_ID = GenerateSignature(P, n, IKey_Pr, m_bytes)
print("h=",h_ID)
print("s=",s_ID)

print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

print("Sending signature and my IKEY to server via IKRegReq() function in json format")
VerifySignature(P, n, s_ID, h_ID, IKey_Pub, m_bytes)
IKRegReq(h_ID, s_ID, IKey_Pub.x, IKey_Pub.y)
#ID:27979 CODE:217863
print("Received the verification code through email")

print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

code = int(input("Enter verification code which is sent to you:"))

print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")


print("Sending the verification code to server via IKRegVerify() function in json format")
IKRegVerify(code)

print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

# IK.Prv: 97323158359057335879926940681523800236894583524964788469161931873644716637006
# IK.Pub.x: 112333152581060521246592258861274879721045573066791896723309494540507310404930
# IK.Pub.y: 36086122693017296143153428109189381264176059859740811556648999898752495394832

print("Generating SPK...")
SPKpri, SPKpub = GenerateKey(P, n)
print("Private SPK: ", SPKpri)
print("Public SPK.x:", SPKpub.x)
print("Public SPK.y:", SPKpub.y)

SPKpub_x_bytes = bytes(SPKpub.x)
SPKpub_y_bytes = bytes(SPKpub.y)
SPK_msg = SPKpub_x_bytes + SPKpub_y_bytes
print("Convert SPK.x and SPK.y to bytes in order to sign them then concatenate them")
print("Result will be like: ", SPK_msg)

print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

print("\nSignature of my SPK is:")
h_SPK, s_SPK = GenerateSignature(P, n, IKey_Pr, SPK_msg)
print("h=",h_SPK)
print("s=",s_SPK)
print("Sending SPK and the signatures to the server via SPKReg() function in json format...")

print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

SPKReg(h_SPK, s_SPK, SPKpub.x, SPKpub.y)


h_SPK_bytes = bytes(h_SPK)
s_SPK_bytes = bytes(s_SPK)


print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

VerifySignature(P, n, s_SPK, h_SPK, IKey_Pub, SPK_msg)

print("Creating HMAC key (Diffie Hellman)")

# IK.Pub.x: 91840277762038610528104510036556067668379485167655243843427924422671274810369
# IK.Pub.y: 5542379812872722349100199160581732233709254615605625043348487608023385927420

T = SPKpri * IKey_Ser
Tx_bytes = bytes(T.x)
Ty_bytes = bytes(T.y)
U = b'TheHMACKeyToSuccess' + Ty_bytes + Tx_bytes
hash_obj = SHA3_256.new(U)
k_HMAC = int.from_bytes(hash_obj.digest(), 'big') % n
k_HMAC_bytes = bytes(k_HMAC)
print("T is ("+hex(T.x)+" , " + hex(T.y) + ")")
print("U is ",U)
print("HMAC key is created ", k_HMAC_bytes)

print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

print("Creating OTKs starting from index 0...")

OTK_list = []

for i in range(11):
    print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

    OTKpri, OTKpub = GenerateKey(P, n)
    print(str(i)+"th key generated. Private Part="+ str(OTKpri))
    print("Public (x coordinate)=",OTKpub.x)
    print("Public (y coordinate)=",OTKpub.y)
    OTKpub_x_bytes = bytes(OTKpub.x)
    OTKpub_y_bytes = bytes(OTKpub.y)
    OTK_msg = OTKpub_x_bytes + OTKpub_y_bytes
    print("x and y coordinates of the OTK converted to bytes and concatanated")
    print("Message ", OTK_msg)
    hMAC = HMAC.new(key=k_HMAC_bytes, msg=OTK_msg, digestmod=SHA256)
    print("HMAC is calculated and converted with 'hexdigest()': ", hMAC.hexdigest())
    OTKReg(i, OTKpub.x, OTKpub.y, hMAC.hexdigest())

    # tmp = [OTKpri,OTKpub]
    OTK_list.append(OTKpri)


print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")


print("OTK keys were generated successfully!")
print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

f = open('spk.txt', 'w', encoding="utf-8")
f.write(str(SPKpri))
f.close()

tba = ""
for x in range(len(OTK_list)):
    tba += str(OTK_list[x]) + "\n"

f = open('otk.txt', 'w', encoding="utf-8")
f.write(tba)
f.close()



"""
print("Trying to delete OTKs...")

h_OTK, s_OTK = GenerateSignature(P,n, IKey_Pr, m_bytes)
#ResetOTK(h_OTK, s_OTK)



print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")
print("Trying to delete OTKs but sending wrong signatures...")
#ResetOTK(450430861948265912643210832689461844313112391292897130038798, 3135004869191870755698019447739000463844014886344290) #random 

print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")
print("Trying to delete SPK...")


h_SPK, s_SPK = GenerateSignature(P,n, IKey_Pr, m_bytes)
#ResetSPK(h_SPK, s_SPK)



print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")
print("Trying to delete Identity Key...")
#ResetIK(input("Enter rcode:"))
"""