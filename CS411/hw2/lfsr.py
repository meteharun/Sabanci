import copy 
import numpy as np
def lfsr_decrypt(ciphertext, initial_state, connection_polynomial):
    lfsr_state = initial_state.copy()
    connection_polynomial = connection_polynomial[::-1]  # Reverse the polynomial coefficients for correct indexing

    plaintext = []

    for ciphertext_bit in ciphertext:
        keystream_bit = lfsr_state[0]  # The output bit is the leftmost bit of the LFSR state
        plaintext_bit = ciphertext_bit ^ keystream_bit

        # XOR the output bit with the rightmost bit of the connection polynomial
        feedback_bit = int(np.dot(lfsr_state, connection_polynomial[:len(lfsr_state)]) % 2)

        # Update the LFSR state
        lfsr_state = [feedback_bit] + lfsr_state[:-1]

        plaintext.append(plaintext_bit)

    return plaintext
def invert_polynomial(coefficients):
    # Find the reciprocal polynomial using numpy
    C_inv = np.poly1d(np.reciprocal(coefficients))
    return C_inv

def find_initial_state(C_inv, output_sequence):
    # Apply the inverted polynomial to the output sequence
    initial_state = np.mod(np.convolve(C_inv.coeffs, output_sequence), 2)[:len(C_inv.coeffs) - 1]
    return initial_state

def lfsr_encryption(message, key_stream):
    ciphertext = [str(int(message[i]) ^ int(key_stream[i])) for i in range(len(message))]
    return ''.join(ciphertext)

def lfsr_decryption(ciphertext, key_stream):
    decrypted_message = [str(int(ciphertext[i]) ^ int(key_stream[i])) for i in range(len(ciphertext))]
    return ''.join(decrypted_message)
def get_keystream(plaintext, ciphertext):
    keystream = [int(plaintext[i]) ^ int(ciphertext[i]) for i in range(len(plaintext))]
    return keystream
def ASCII2bin(msg):
    M_i = []
    Mlen = len(msg)
    for i in range(0,Mlen):
        ascii_no = ord(msg[i])
        ascii_bin = bin(ascii_no)
        char_len = len(ascii_bin)
        if(char_len<9):
            for j in range(0,9-char_len):
                M_i.append(0)
        for j in range(2,char_len):
            M_i.append(int(ascii_bin[j]))
    return M_i

# Retransformation to see the decrypted message
def bin2ASCII(msg):
    res = list()
    for i in range(len(msg)//7):
        bins = msg[:7]
        str_bin = ''.join(str(x) for x in bins)
        res.append(chr(int(str_bin,2)))
        msg = msg[7:]
    return "".join(res)

def LFSR(C, S):
    L = len(S)
    fb = 0
    out = S[L-1]
    for i in range(0,L):
        fb = fb^(S[i]&C[i+1])
    for i in range(L-1,0,-1):
        S[i] = S[i-1]

    S[0] = fb
    return out

def FindPeriod(s):
    n = len(s)
    for T in range(1,n+1):
        chck = 0
        for i in range(0,n-T-1):
            if (s[i] != s[i+T]):
                chck += 1
                break
        if chck == 0:
            break
    if T > n/2:
        return n
    else:
        return T        

def PolPrune(P):
    n = len(P)
    i = n-1
    while (P[i] == 0):
        del P[i]
        i = i-1
    return i

def PolDeg(P):
    n = len(P)
    i = n-1
    while (P[i] == 0):
        i = i-1
    return i

# P gets Q
def PolCopy(Q, P):
    degP = len(P)
    degQ = len(Q)
    if degP >= degQ:
        for i in range(0,degQ):
            Q[i] = P[i]
        for i in range(degQ, degP):
            Q.append(P[i])
    else: # degP < deqQ
        for i in range(0,degP):
            Q[i] = P[i]
        for i in range(degP, degQ):
            Q[i] = 0
        PolPrune(Q)           

def BM(s):
    n = len(s)

    C = []
    B = []
    T = []
    L = 0
    m = -1
    i = 0
    C.append(1)
    B.append(1)

    while(i<n):
        delta = 0
        clen = len(C)
        for j in range(0, clen):
            delta ^= (C[j]*s[i-j])
        if delta == 1:
            dif = i-m
            PolCopy(T, C)
            nlen = len(B)+dif
            if(clen >= nlen):
                for j in range(dif,nlen):
                    C[j] = C[j] ^ B[j-dif]
            else: # increase the degree of C
                for j in range(clen, nlen):
                    C.append(0)
                for j in range(dif, nlen):
                    C[j] = C[j] ^ B[j-dif]
            PolPrune(C)
            if L <= i/2:
                L = i+1-L
                m = i
                PolCopy(B, T)  
        i = i+1    
    return L, C


# Example usage
import random
length = 256
##########################
ctext = [0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0,0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1,1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1,0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1,0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 0,0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0,0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0,0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1,1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0,0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0,1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 1,1, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 0, 1, 1, 0, 1, 1, 1, 1,1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0,1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0,0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 0,0, 1, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 1, 0,1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1,0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1,0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0,1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1, 0, 1, 1, 1]

print ("LFSR: **************")
L = 7
C = [0]*(L+1)
S = [0]*L
    
C[0] = C[1] = C[7] = 1 # 1+x+x^7

for i in range(0,L):            # for random initial state
    S[i] = random.randint(0, 1)
print ("Initial state: ", S) 

keystream = [0]*length
for i in range(0,length):
     keystream[i] = LFSR(C, S)
    
print ("First period: ", FindPeriod(keystream))
print ("L and C(x): ", BM(keystream))
print ("keystream: ", keystream)

msg = "Merhaba arkadaslar"
msg_plain = ASCII2bin(msg)

decrypted = lfsr_encryption(msg_plain,keystream)
print(decrypted)

encrpted = lfsr_decryption(decrypted,keystream)
print(bin2ASCII(encrpted))

erkay_cipher = ctext[len(ctext)-77:]
erkay_plain = ASCII2bin("Erkay Savas")
print("plain:",erkay_plain)
print("cipher:",erkay_cipher)


new_keystream = get_keystream(erkay_plain,erkay_cipher)
print("key:",new_keystream)

print ("First period: ", FindPeriod(new_keystream))
print ("L and C(x): ", BM(new_keystream))
print ("keystream: ", new_keystream)

L, C = BM(new_keystream)
print(L,C)





print(C)
print(S)

S_new = list()
for s in S:
    S_new.append(s)
print(S_new)



ciphertext = [0, 1, 1, 0, 0, 1, 0]  # Replace this with your actual ciphertext list of integers
initial_state = [1, 0, 1]  # Replace this with your known initial state list of integers
connection_polynomial = [1, 1, 0, 1]

dec = lfsr_decrypt(ctext,S_new,C)
print(bin2ASCII(dec))