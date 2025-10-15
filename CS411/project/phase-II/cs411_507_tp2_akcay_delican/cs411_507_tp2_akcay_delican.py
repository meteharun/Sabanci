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

API_URL = 'http://harpoon1.sabanciuniv.edu:9999/'

stuID = 27979
stuIDB = 18007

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

def Setup():
    E = Curve.get_curve('secp256k1')
    return E

def KeyGen(E):
    n = E.order
    P = E.generator
    sA = randint(1,n-1)
    QA = sA*P
    return sA, QA

def SignGen(message, E, sA):
    n = E.order
    P = E.generator
    k = 1748178
    R = k*P
    r = R.x % n
    h = int.from_bytes(SHA3_256.new(r.to_bytes((r.bit_length()+7)//8, byteorder='big')+message).digest(), byteorder='big')%n
    s = (k - sA*h) % n
    return h, s

def SignVer(message, h, s, E, QA):
    n = E.order
    P = E.generator
    V = s*P + h*QA
    v = V.x % n
    h_ = int.from_bytes(SHA3_256.new(v.to_bytes((v.bit_length()+7)//8, byteorder='big')+message).digest(), byteorder='big')%n
    if h_ == h:
        return True
    else:
        return False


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
    print(response.json())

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

############## The new functions of phase 2 ###############

#Pseudo-client will send you 5 messages to your inbox via server when you call this function
def PseudoSendMsg(h,s):
    mes = {'ID':stuID, 'H': h, 'S': s}
    print("Sending message is: ", mes)
    response = requests.put('{}/{}'.format(API_URL, "PseudoSendMsg"), json = mes)		
    print(response.json())

#Get your messages. server will send 1 message from your inbox
def ReqMsg(h,s):
    mes = {'ID':stuID, 'H': h, 'S': s}
    print("Sending message is: ", mes)
    response = requests.get('{}/{}'.format(API_URL, "ReqMsg"), json = mes)	
    print(response.json())	
    if((response.ok) == True): 
        res = response.json()
        return res["IDB"], res["OTKID"], res["MSGID"], res["MSG"], res["IK.X"], res["IK.Y"], res["EK.X"], res["EK.Y"]

#Get the list of the deleted messages' ids.
def ReqDelMsg(h,s):
    mes = {'ID':stuID, 'H': h, 'S': s}
    print("Sending message is: ", mes)
    response = requests.get('{}/{}'.format(API_URL, "ReqDelMsgs"), json = mes)      
    print(response.json())      
    if((response.ok) == True): 
        res = response.json()
        return res["MSGID"]

#If you decrypted the message, send back the plaintext for checking
def Checker(stuID, stuIDB, msgID, decmsg):
    mes = {'IDA':stuID, 'IDB':stuIDB, 'MSGID': msgID, 'DECMSG': decmsg}
    print("Sending message is: ", mes)
    response = requests.put('{}/{}'.format(API_URL, "Checker"), json = mes)		
    print(response.json())

def bytes(message):
    return message.to_bytes((message.bit_length() + 7) // 8, byteorder='big')


E = Setup()
#server's Identitiy public key
IKey_Ser = Point(13235124847535533099468356850397783155412919701096209585248805345836420638441, 93192522080143207888898588123297137412359674872998361245305696362578896786687, E)

print("Checking the inbox for incoming messages")
print("+++++++++++++++++++++++++++++++++++++++++++++\n\n")

id_bytes = bytes(stuID)

with open('ikey.txt') as f:
    IKey_pr = int(f.readline().strip('\n'))

with open('spk.txt') as f:
    SPK_pr = int(f.readline().strip('\n'))

with open('otk.txt') as f:
    OTK_pr_list = [int(line.rstrip('\n')) for line in f]





print("Signing my stuID with my private IK\n\nIn signature generation I fixed the random variable to 1748178 so that you can re-generate if you want\n\n")
h_ID, s_ID = SignGen(id_bytes, E, IKey_pr)
PseudoSendMsg(h_ID, s_ID)
k_KDF = None
incoming_messages = []
for x in range(5):
    print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

    try:
        IDB, OTK_ID, MSG_ID, MSG, IK_X, IK_Y, EK_X, EK_Y = ReqMsg(h_ID, s_ID)
        
        print(f"\n\nI got this from client {stuIDB}: {MSG} \n\n")
        
        print("Converting message to bytes to decrypt it...\n\n")
        message_bytes= bytes(MSG)
        print(f"Converted message is: {str(message_bytes)}")

        nonce = message_bytes[:8]
        mac = message_bytes[-32:]
        ciphertext = message_bytes[8:-32]
        
        print("Generating the key Ks, Kenc, & Khmac and then the HMAC value ..\n\n")
        if x == 0:
            IK_B_pub = Point(int(IK_X), int(IK_Y), E)
            EK_B_pub = Point(int(EK_X), int(EK_Y), E)
            T1 = IK_B_pub * SPK_pr
            T2 = EK_B_pub * IKey_pr
            T3 = EK_B_pub * SPK_pr
            T4 = EK_B_pub * OTK_pr_list[int(OTK_ID)]
            
            U = bytes(T1.x) + bytes(T1.y) + bytes(T2.x) + bytes(T2.y) + bytes(T3.x) + bytes(T3.y) + bytes(T4.x) + bytes(T4.y) + b'WhatsUpDoc'
            
            
            hash_obj = SHA3_256.new(U)
            k_S = int.from_bytes(hash_obj.digest(), 'big') % E.order
            k_KDF = k_S
        
        
        hash_obj2 = SHA3_256.new(bytes(k_KDF) + b'JustKeepSwimming')
        k_ENC = int.from_bytes(hash_obj2.digest(), 'big') % E.order
        
        hash_obj3 = SHA3_256.new(bytes(k_KDF) + bytes(k_ENC) + b'HakunaMatata')
        k_HMAC = int.from_bytes(hash_obj3.digest(), 'big') % E.order
        
        hash_obj4 = SHA3_256.new(bytes(k_ENC) + bytes(k_HMAC) + b'OhanaMeansFamily')
        k_KDF = int.from_bytes(hash_obj4.digest(), 'big') % E.order
        
        
        
        print(f"Incoming hmac is: {str(mac)}\n\n")
        h = HMAC.new(key=bytes(k_HMAC), digestmod=SHA256)
        h.update(ciphertext)
        invalid_hmac = True
        try:
            h.verify(mac)
            print("Hmac value is verified\n\n")
            invalid_hmac = False
        except ValueError:
            print("Hmac value couldn't be verified\n\n")
        
        if invalid_hmac:
            Checker(stuID, stuIDB, MSG_ID, decmsg="INVALIDHMAC")
            incoming_messages.append("!!INVALIDHMAC!!")
        else:
            cipher = AES.new(bytes(k_ENC), AES.MODE_CTR, nonce=nonce)
            plaintext = cipher.decrypt(ciphertext)
            print("The collected plaintext: ", plaintext.decode())
            Checker(stuID, stuIDB, MSG_ID, decmsg=plaintext.decode())
            incoming_messages.append(plaintext.decode())
            

    except Exception as e:
        print(e)
        

print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")
    
deleted_messages = ReqDelMsg(h_ID, s_ID)

print("Checking whether there were some deleted messages!!")
print("==========================================")
for x in range(len(incoming_messages)):
    if incoming_messages[x] == "!!INVALIDHMAC!!":
        continue
    
    if deleted_messages == None or x+1 not in deleted_messages:
        print(f"Message {x+1} - {incoming_messages[x]} - Read")
    else:
        print(f"Message {x+1} - Was deleted by sender - X")
