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
        return int(res['numMSG']), int(res['numOTK']), res['StatusMSG']
    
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


IKey_pr , IKey_pub = KeyGen(E)
print("Here is my private Identity Key")
print(IKey_pr)
print(f"My ID number is {stuID}")

id_bytes = bytes(stuID)
print(f"Converted my ID to bytes in order to sign it: {str(id_bytes)}")

h_ID, s_ID = SignGen(id_bytes, E, IKey_pr)

print("Signature of my id number is:")
print(f"h= {h_ID}")
print(f"s= {s_ID}")
print("Sending signature and my IKEY to server via IKRegReq() function in json format")
IKRegReq(h_ID, s_ID, IKey_pub.x, IKey_pub.y)
print("Received the verification code through email")
code = int(input("Enter verification code which is sent to you:"))
print("Sending the verification code to server via IKRegVerify() function in json format")
IKRegVerify(code)
print("Generating SPK...")
SPKpri, SPKpub = KeyGen(E)
print("Private SPK: ", SPKpri)
print("Public SPK.x:", SPKpub.x)
print("Public SPK.y:", SPKpub.y)

SPKpub_x_bytes = bytes(SPKpub.x)
SPKpub_y_bytes = bytes(SPKpub.y)
SPK_msg = SPKpub_x_bytes + SPKpub_y_bytes
print("Convert SPK.x and SPK.y to bytes in order to sign them then concatenate them")
print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

print("\nSignature of my SPK is:")
h_SPK, s_SPK = SignGen(SPK_msg, E, IKey_pr)
print("h=",h_SPK)
print("s=",s_SPK)
print("Sending SPK and the signatures to the server via SPKReg() function in json format...")
print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

SPKReg(h_SPK, s_SPK, SPKpub.x, SPKpub.y)

print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

print("Creating HMAC key (Diffie Hellman)")
T = SPKpri * IKey_Ser
Tx_bytes = bytes(T.x)
Ty_bytes = bytes(T.y)
U = b'TheHMACKeyToSuccess' + Ty_bytes + Tx_bytes
hash_obj = SHA3_256.new(U)
k_HMAC = int.from_bytes(hash_obj.digest(), 'big') % E.order
k_HMAC_bytes = bytes(k_HMAC)
print("HMAC key is created ", k_HMAC_bytes)

print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

print("Creating OTKs starting from index 0...")

OTK_list = {}

for i in range(10):

    OTKpri, OTKpub = KeyGen(E)
    OTKpub_x_bytes = bytes(OTKpub.x)
    OTKpub_y_bytes = bytes(OTKpub.y)
    OTK_msg = OTKpub_x_bytes + OTKpub_y_bytes
    hMAC = HMAC.new(key=k_HMAC_bytes, msg=OTK_msg, digestmod=SHA256)
    OTKReg(i, OTKpub.x, OTKpub.y, hMAC.hexdigest())

    # tmp = [OTKpri,OTKpub]
    OTK_list[i] = OTKpri
    
print("OTK keys were generated successfully!")
print(OTK_list)
print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")


print("Signing my stuID with my private IK (random variable fixed to 1748178)\n\n")
h_ID, s_ID = SignGen(id_bytes, E, IKey_pr)
print("Telling pseudo-client to send me five messages!\n")
PseudoSendMsgPH3(h_ID, s_ID)
incoming_messages = []
print("Checking for my OTK's, if it is less than 10 I will register some OTK's to make it 10.\n")
num_msg, num_otk, msg = Status(stuID, h_ID, s_ID)
while num_otk != 10:
    OTKpri, OTKpub = KeyGen(E)
    OTKpub_x_bytes = bytes(OTKpub.x)
    OTKpub_y_bytes = bytes(OTKpub.y)
    OTK_msg = OTKpub_x_bytes + OTKpub_y_bytes
    hMAC = HMAC.new(key=k_HMAC_bytes, msg=OTK_msg, digestmod=SHA256)
    id = random.randint(0, 10000)
    while id in OTK_list:
        id = random.randint(0, 10000)
    
    OTKReg(id, OTKpub.x, OTKpub.y, hMAC.hexdigest())
    num_otk += 1
    
print("Rechecking to see I have 10 OTK's registered.\n")
num_msg, num_otk, msg = Status(stuID, h_ID, s_ID)
    
print("\nStarting to receive unread messages from the server one by one.\n")
for x in range(5):
    print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

    try:
        IDB, OTK_ID, MSG_ID, MSG, IK_X, IK_Y, EK_X, EK_Y = ReqMsg(h_ID, s_ID)
        
        print(f"\n\nI got this from client {stuIDB}: {MSG} \n\n")
        print("Converting message to bytes to decrypt it...\n\n")
        nonce, ciphertext, mac = preprocess_message(MSG)
        
        print("Generating the key Ks, Kenc, & Khmac and then the HMAC value ..\n\n")
        
        IK_B_pub = Point(int(IK_X), int(IK_Y), E)
        EK_B_pub = Point(int(EK_X), int(EK_Y), E)
            
        k_ENC, k_HMAC = calculate_key_chain_receiver(IK_B_pub, EK_B_pub, SPKpri, IKey_pr, OTK_list[int(OTK_ID)], E, MSG_ID)
        
        print(f"Incoming hmac is: {str(mac)}\n\n")
        mac_verified = verify_mac(k_HMAC, ciphertext, mac)
        
        if not mac_verified:
            Checker(stuID, stuIDB, MSG_ID, decmsg="INVALIDHMAC")
            incoming_messages.append([MSG_ID,"!!INVALIDHMAC!!"])
        else:
            cipher = AES.new(bytes(k_ENC), AES.MODE_CTR, nonce=nonce)
            plaintext = cipher.decrypt(ciphertext)
            print("The collected plaintext: ", plaintext.decode())
            Checker(stuID, stuIDB, MSG_ID, decmsg=plaintext.decode())
            incoming_messages.append([MSG_ID, plaintext.decode()])
            

    except Exception as e:
        print(e)

print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")
    
deleted_messages = ReqDelMsg(h_ID, s_ID)

print("Checking whether there were some deleted messages!!\n")
print("==========================================")
for x in range(len(incoming_messages)):
    if incoming_messages[x][1] == "!!INVALIDHMAC!!":
        continue
    
    if deleted_messages == None or x+1 not in deleted_messages:
        print(f"Message {x+1} - {incoming_messages[x][1]} - Read")
    else:
        print(f"Message {x+1} - Was deleted by sender - X")

print("Starting to re-encrypt and send the incoming decrypted messages with valid MAC's to the server.\n")   
stuIDB = 18007
target_bytes = bytes(stuIDB)
print("Signing the receiver's id so that I can request the key bundle of it from the server.\n")
h_TR, s_TR = SignGen(target_bytes, E, IKey_pr)
print(f"Requesting key bundle of the receiver with id {stuIDB} \n")
OTK_ID, IK_X, IK_Y, SPK_X, SPK_Y, SPK_H, SPK_S, OTK_X, OTK_Y = reqKeyBundle(stuID,stuIDB, h_TR, s_TR)
print("Verifying the SPK...")
IK_rec = Point(int(IK_X), int(IK_Y), E)
verify_spk = SignVer(bytes(int(SPK_X)) + bytes(int(SPK_Y)), SPK_H, SPK_S, E, IK_rec)
print(f"Is spk verified? {verify_spk}\n")
print("The other party's OTK public key is acquired from the server ...")

h_ID, s_ID = SignGen(id_bytes, E, IKey_pr)

print("Creating one ephemeral key pair for the message block I will encrpypt and send to server.\n")
EK_pr, EK_pub = KeyGen(E)
k_KDF = None
for x in range(len(incoming_messages)):
    
    print("\n+++++++++++++++++++++++++++++++++++++++++++++")
    print("Getting a message from the inbox ...")
    message = incoming_messages[x][1]
    message_id = incoming_messages[x][0]
    print(f"Message id is {message_id} and the plain message that is going to be sent is {message}\n")
    
    
    
    if x == 0:
        print("Generating the KDF chain for the encryption and the MAC value generation")
        print("Generating session key / Phase 3...\n")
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
    
    if message == "!!INVALIDHMAC!!":
        print("Since the MAC of this incoming message is not valid, I am not sending this message. \n")
        continue
    
    #nonce = get_random_bytes(8)
    
    cipher = AES.new(bytes(k_ENC), AES.MODE_CTR)
    ciphertext = cipher.encrypt(str.encode(message))
    with_nonce = cipher.nonce + ciphertext
    print(f"The message is encrpyted and 8 byte nonce appended to beginning of the ciphertext: {with_nonce}\n\n")
    
    
    h = HMAC.new(key=bytes(k_HMAC), digestmod=SHA256)
    h.update(ciphertext)
    mac = h.digest()
    print(f"The mac is generated for the ciphertext: {mac}\n\n")
    
    print("Combining the nonce, ciphertext, mac as bytes, then converting them to integer as it should be transferred in that form.\n")
    toBeSend = int.from_bytes(with_nonce + mac, "big")
    
    print("\nSending the message to the server, so it would deliver it to pseudo-client/user whenever it is active ...\n")
    SendMsg(stuID, stuIDB, OTK_ID, message_id, toBeSend, IKey_pub.x, IKey_pub.y, EK_pub.x, EK_pub.y)

print("\n+++++++++++++++++++++++++++++++++++++++++++++\n")

def send_message(my_id ,receiver_id, message):
    target_bytes = bytes(receiver_id)
    h_TR, s_TR = SignGen(target_bytes, E, IKey_pr)
    OTK_ID, IK_X, IK_Y, SPK_X, SPK_Y, SPK_H, SPK_S, OTK_X, OTK_Y = reqKeyBundle(my_id, receiver_id, h_TR, s_TR)
    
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
    for x in range(5):
        try:
            IDB, OTK_ID, MSG_ID, MSG, IK_X, IK_Y, EK_X, EK_Y = ReqMsg(h_ID, s_ID)

            print(f"\n\nI got this from client {IDB}: {MSG} \n\n")
            print("Converting message to bytes to decrypt it...\n\n")

            nonce, ciphertext, mac = preprocess_message(MSG)

            
            IK_B_pub = Point(int(IK_X), int(IK_Y), E)
            EK_B_pub = Point(int(EK_X), int(EK_Y), E)    
                
            k_ENC, k_HMAC = calculate_key_chain_receiver(IK_B_pub, EK_B_pub, SPKpri, IKey_pr, OTK_list[int(OTK_ID)], E, MSG_ID)
                
            print(f"Incoming hmac is: {str(mac)}\n\n")
            mac_verified = verify_mac(k_HMAC, ciphertext, mac)
            
            cipher = AES.new(bytes(k_ENC), AES.MODE_CTR, nonce=nonce)
            plaintext = cipher.decrypt(ciphertext)
            print("The collected plaintext: ", plaintext.decode())
        except Exception as e:
            print(e)
        


    

#send_message(27820, 27820, "geldi mi?")
#receive_message()
    

    
    
    

