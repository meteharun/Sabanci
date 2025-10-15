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
from Crypto.Random import get_random_bytes

API_URL = 'http://harpoon1.sabanciuniv.edu:9999/'

stuID = 27979
stuIDB = 27820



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
    global E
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
    mes = {'ID': stuID, 'H': h, 'S': s, 'IKPUB.X': x, 'IKPUB.Y': y}
    print("Sending message is: ", mes)
    response = requests.put('{}/{}'.format(API_URL, "IKRegReq"), json = mes)		
    if((response.ok) == False): print(response.json())

def IKRegVerify(code):
    mes = {'ID': stuID, 'CODE': code}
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
    mes = {'ID': stuID, 'KEYID': keyID, 'OTKI.X': x, 'OTKI.Y': y, 'HMACI': hmac}
    print("Sending message is: ", mes)
    response = requests.put('{}/{}'.format(API_URL, "OTKReg"), json = mes)		
    print(response.json())
    if((response.ok) == False): return False
    else: return True


def ResetIK(rcode):
    mes = {'ID': stuID, 'RCODE': rcode}
    print("Sending message is: ", mes)
    response = requests.delete('{}/{}'.format(API_URL, "ResetIK"), json = mes)		
    print(response.json())
    if((response.ok) == False): return False
    else: return True

def ResetSPK(h,s):
    mes = {'ID': stuID, 'H': h, 'S': s}
    print("Sending message is: ", mes)
    response = requests.delete('{}/{}'.format(API_URL, "ResetSPK"), json = mes)		
    print(response.json())
    if((response.ok) == False): return False
    else: return True

def ResetOTK(h,s):
    mes = {'ID': stuID, 'H': h, 'S': s}
    print("Sending message is: ", mes)
    response = requests.delete('{}/{}'.format(API_URL, "ResetOTK"), json=mes)
    print(response.json())



############## The new functions of phase 2 ###############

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


############## The new functions of phase 3 ###############

#Pseudo-client will send you 5 messages to your inbox via server when you call this function
def PseudoSendMsgPH3(h,s):
    mes = {'ID': stuID, 'H': h, 'S': s}
    print("Sending message is: ", mes)
    response = requests.put('{}/{}'.format(API_URL, "PseudoSendMsgPH3"), json=mes)
    print(response.json())

# Send a message to client idB
def SendMsg(idA, idB, otkID, msgid, msg, ikx, iky, ekx, eky):
    mes = {"IDA": idA, "IDB": idB, "OTKID": int(otkID), "MSGID": msgid, "MSG": msg, "IK.X": ikx, "IK.Y": iky, "EK.X": ekx, "EK.Y": eky}
    print("Sending message is: ", mes)
    response = requests.put('{}/{}'.format(API_URL, "SendMSG"), json=mes)
    print(response.json())    


# Receive KeyBundle of the client stuIDB
def reqKeyBundle(stuID, stuIDB, h, s):
    key_bundle_msg = {'IDA': stuID, 'IDB':stuIDB, 'S': s, 'H': h}
    print("Requesting party B's Key Bundle ...")
    response = requests.get('{}/{}'.format(API_URL, "ReqKeyBundle"), json=key_bundle_msg)
    print(response.json()) 
    if((response.ok) == True):
        res = response.json()
        return res['KEYID'], res['IK.X'], res['IK.Y'], res['SPK.X'], res['SPK.Y'], res['SPK.H'], res['SPK.s'], res['OTK.X'], res['OTK.Y']
        
    else:
        return -1, 0, 0, 0, 0, 0, 0, 0, 0

def bytes(message):
    return message.to_bytes((message.bit_length() + 7) // 8, byteorder='big')


#Status control. Returns #of messages and remained OTKs
def Status(stuID, h, s):
    mes = {'ID': stuID, 'H': h, 'S': s}
    print("Sending message is: ", mes)
    response = requests.get('{}/{}'.format(API_URL, "Status"), json=mes)
    print(response.json())
    if (response.ok == True):
        res = response.json()
        return res['numMSG'], res['numOTK'], res['StatusMSG']
    
def verify_mac(key, ciphertext, mac):
    h = HMAC.new(key=bytes(key), digestmod=SHA256)
    h.update(ciphertext)
    invalid_hmac = True
    try:
        h.verify(mac)
        print(f"The calculated hmac is: {h.digest()}")
        print("Hmac value is verified\n\n")
        
        invalid_hmac = False
    except ValueError:
        print("Hmac value couldn't be verified\n\n")
    
    return not invalid_hmac

def calculate_kS_receiver(IK_pub, EK_pub, SPK_pr, IK_pr, OTK_pr, E):
    T1 = IK_pub * SPK_pr
    T2 = EK_pub * IK_pr
    T3 = EK_pub * SPK_pr
    T4 = EK_pub * OTK_pr
    
    U = bytes(T1.x) + bytes(T1.y) + bytes(T2.x) + bytes(T2.y) + bytes(T3.x) + bytes(T3.y) + bytes(T4.x) + bytes(T4.y) + b'WhatsUpDoc'
    
    hash_obj = SHA3_256.new(U)
    k_S = int.from_bytes(hash_obj.digest(), 'big') % E.order
    return k_S

def preprocess_message(message):
    message_bytes = bytes(message)
    print(f"Converted message is: {str(message_bytes)}")
    nonce = message_bytes[:8]
    mac = message_bytes[-32:]
    ciphertext = message_bytes[8:-32]
    
    return nonce, ciphertext, mac

def calculate_key_chain_receiver(IK_pub, EK_pub, SPK_pr, IK_pr, OTK_pr, E, rounds):
    k_KDF = calculate_kS_receiver(IK_pub, EK_pub, SPK_pr, IK_pr, OTK_pr, E)
    
    for x in range(rounds):
        hash_obj2 = SHA3_256.new(bytes(k_KDF) + b'JustKeepSwimming')
        k_ENC = int.from_bytes(hash_obj2.digest(), 'big') % E.order
        
        hash_obj3 = SHA3_256.new(bytes(k_KDF) + bytes(k_ENC) + b'HakunaMatata')
        k_HMAC = int.from_bytes(hash_obj3.digest(), 'big') % E.order
        
        hash_obj4 = SHA3_256.new(bytes(k_ENC) + bytes(k_HMAC) + b'OhanaMeansFamily')
        k_KDF = int.from_bytes(hash_obj4.digest(), 'big') % E.order
    
    return k_ENC, k_HMAC


E = Setup()

IKey_Ser = Point(13235124847535533099468356850397783155412919701096209585248805345836420638441, 93192522080143207888898588123297137412359674872998361245305696362578896786687, E)

with open('ikey.txt') as f:
    IKey_pr = int(f.readline().strip('\n'))
    
with open("ikey_pub.txt") as f:
    IKey_pub_r = [int(line.rstrip('\n')) for line in f]
    IKey_pub = Point(IKey_pub_r[0], IKey_pub_r[1], E)

with open('spk.txt') as f:
    SPK_pr = int(f.readline().strip('\n'))

with open('otk.txt') as f:
    OTK_pr_list = [int(line.rstrip('\n')) for line in f]
    
id_bytes = bytes(stuID)

def send_message(my_id ,receiver_id, message):
    target_bytes = bytes(receiver_id)
    h_TR, s_TR = SignGen(target_bytes, E, IKey_pr)
    OTK_ID, IK_X, IK_Y, SPK_X, SPK_Y, SPK_H, SPK_S, OTK_X, OTK_Y = reqKeyBundle(my_id, receiver_id, h_TR, s_TR)
    
    IK_rec = Point(int(IK_X), int(IK_Y), E)
    verify_spk = SignVer(bytes(int(SPK_X)) + bytes(int(SPK_Y)), SPK_H, SPK_S, E, IK_rec)
    print(f"Is spk verified? {verify_spk}\n")
    
    k_KDF = None
    EK_pr, EK_pub = KeyGen(E)
    
    SPK_pub_receiver = Point(int(SPK_X), int(SPK_Y), E)
    IK_pub_receiver = Point(int(IK_X), int(IK_Y), E)
    OTK_pub_receiver = Point(int(OTK_X), int(OTK_Y), E)

    T1 = SPK_pub_receiver * IKey_pr
    T2 = EK_pr * IK_pub_receiver
    T3 = EK_pr * SPK_pub_receiver
    T4 = EK_pr * OTK_pub_receiver
    U = bytes(T1.x) + bytes(T1.y) + bytes(T2.x) + bytes(T2.y) + bytes(T3.x) + bytes(T3.y) + bytes(T4.x) + bytes(T4.y) + b'WhatsUpDoc'
    print("U is", U)
    hash_obj = SHA3_256.new(U)
    k_S = int.from_bytes(hash_obj.digest(), 'big') % E.order
    k_KDF = k_S
    
    hash_obj2 = SHA3_256.new(bytes(k_KDF) + b'JustKeepSwimming')
    k_ENC = int.from_bytes(hash_obj2.digest(), 'big') % E.order
    
    hash_obj3 = SHA3_256.new(bytes(k_KDF) + bytes(k_ENC) + b'HakunaMatata')
    k_HMAC = int.from_bytes(hash_obj3.digest(), 'big') % E.order
    
    hash_obj4 = SHA3_256.new(bytes(k_ENC) + bytes(k_HMAC) + b'OhanaMeansFamily')
    k_KDF = int.from_bytes(hash_obj4.digest(), 'big') % E.order
    
    #nonce = get_random_bytes(8)
    cipher = AES.new(bytes(k_ENC), AES.MODE_CTR)
    ciphertext = cipher.encrypt(str.encode(message))
    with_nonce = cipher.nonce + ciphertext
    
    
    h = HMAC.new(key=bytes(k_HMAC), digestmod=SHA256)
    h.update(ciphertext)
    mac = h.digest()
    
    
    toBeSend = int.from_bytes(with_nonce + mac, "big")
    
    print("Sending the message to the server, so it would deliver it to pseudo-client/user whenever it is active ...")
    SendMsg(my_id, receiver_id, OTK_ID, 1, toBeSend, IKey_pub.x, IKey_pub.y, EK_pub.x, EK_pub.y)
    
def receive_message():
    h_ID, s_ID = SignGen(id_bytes, E, IKey_pr)
    for x in range(1):
        try:
            IDB, OTK_ID, MSG_ID, MSG, IK_X, IK_Y, EK_X, EK_Y = ReqMsg(h_ID, s_ID)

            print(f"\n\nI got this from client {IDB}: {MSG} \n\n")
            print("Converting message to bytes to decrypt it...\n\n")

            nonce, ciphertext, mac = preprocess_message(MSG)

            
            IK_B_pub = Point(int(IK_X), int(IK_Y), E)
            EK_B_pub = Point(int(EK_X), int(EK_Y), E)    
                
            k_ENC, k_HMAC = calculate_key_chain_receiver(IK_B_pub, EK_B_pub, SPK_pr, IKey_pr, OTK_pr_list[int(OTK_ID)], E, MSG_ID)
                
            print(f"Incoming hmac is: {str(mac)}\n\n")
            mac_verified = verify_mac(k_HMAC, ciphertext, mac)
            
            cipher = AES.new(bytes(k_ENC), AES.MODE_CTR, nonce=nonce)
            plaintext = cipher.decrypt(ciphertext)
            print("The collected plaintext: ", plaintext.decode())
        except Exception as e:
            print(e)
        


    

send_message(27979, 27820, "SA")
#receive_message()
    

    
    
    

