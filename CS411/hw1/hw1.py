import math
import random
import fractions
from collections import Counter

# This is method to compute Euler's function
# The method here is based on "counting", which is not good for large numbers in cryptography
def phi(n):
    amount = 0
    for k in range(1, n + 1):
        if math.gcd(n, k) == 1:
            amount += 1
    return amount

# The extended Euclidean algorithm (EEA)
def egcd(a, b):
    x,y, u,v = 0,1, 1,0
    while a != 0:
        q, r = b//a, b%a
        m, n = x-u*q, y-v*q
        b,a, x,y, u,v = a,r, u,v, m,n
    gcd = b
    return gcd, x, y

# Modular inverse algorithm that uses EEA
def modinv(a, m):
    if a < 0:
        a = m+a
    gcd, x, y = egcd(a, m)
    if gcd != 1:
        return None  # modular inverse does not exist
    else:
        return x % m

# You can use the the following variables for encoding an decoding of English letters    
lowercase = {'a':0, 'b':1, 'c':2, 'd':3, 'e':4, 'f':5, 'g':6, 'h':7, 'i':8,
         'j':9, 'k':10, 'l':11, 'm':12, 'n':13, 'o':14, 'p':15, 'q':16,
         'r':17, 's':18,  't':19, 'u':20, 'v':21, 'w':22, 'x':23, 'y':24,
         'z':25}

uppercase ={'A':0, 'B':1, 'C':2, 'D':3, 'E':4, 'F':5, 'G':6, 'H':7, 'I':8,
         'J':9, 'K':10, 'L':11, 'M':12, 'N':13, 'O':14, 'P':15, 'Q':16,
         'R':17, 'S':18,  'T':19, 'U':20, 'V':21, 'W':22, 'X':23, 'Y':24,
         'Z':25}

inv_lowercase = {0:'a', 1:'b', 2:'c', 3:'d', 4:'e', 5:'f', 6:'g', 7:'h', 8:'i',
         9:'j', 10:'k', 11:'l', 12:'m', 13:'n', 14:'o', 15:'p', 16:'q',
         17:'r', 18:'s', 19:'t', 20:'u', 21:'v', 22:'w', 23:'x', 24:'y',
         25:'z'}

inv_uppercase = {0:'A', 1:'B', 2:'C', 3:'D', 4:'E', 5:'F', 6:'G', 7:'H',
                 8:'I', 9:'J', 10:'K', 11:'L', 12:'M', 13:'N', 14:'O', 15:'P',
                 16:'Q', 17:'R', 18:'S', 19:'T', 20:'U', 21:'V', 22:'W', 23:'X',
                 24:'Y', 25:'Z'}

letter_count = {'A':0, 'B':0, 'C':0, 'D':0, 'E':0, 'F':0, 'G':0, 'H':0, 'I':0,
         'J':0, 'K':0, 'L':0, 'M':0, 'N':0, 'O':0, 'P':0, 'Q':0,
         'R':0, 'S':0,  'T':0, 'U':0, 'V':0, 'W':0, 'X':0, 'Y':0, 'Z':0}


# Note that encyrption and decryption algorithms are slightly different for
# Turkish texts
turkish_alphabet ={'A':0, 'B':1, 'C':2, 'Ç':3, 'D':4, 'E':5, 'F':6, 'G':7, 'Ğ':8, 'H':9, 'I':10,
         'İ': 11, 'J':12, 'K':13, 'L':14, 'M':15, 'N':16, 'O':17, 'Ö':18, 'P':19, 
         'R':20, 'S':21,  'Ş':22, 'T':23, 'U':24, 'Ü':25, 'V':26, 'Y':27,
         'Z':28}

inv_turkish_alphabet = {0:'A', 1:'B', 2:'C', 3:'Ç', 4:'D', 5:'E', 6:'F', 7:'G', 8:'Ğ', 9:'H',
              10:'I', 11:'İ', 12:'J', 13:'K', 14:'L', 15:'M', 16:'N', 17:'O', 18:'Ö',
              19:'P', 20:'R', 21:'S',  22:'Ş', 23:'T', 24:'U', 25:'Ü', 26:'V',
              27:'Y', 28:'Z'}

# Affine cipher encryption and decryption routines only for English texts
def Affine_Enc(ptext, key):
    plen = len(ptext)
    ctext = ''
    for i in range (0,plen):
        letter = ptext[i]
        if letter in lowercase:
            poz = lowercase[letter]
            poz = (key.alpha*poz+key.beta)%26
            #print poz
            ctext += inv_lowercase[poz]
        elif letter in uppercase:
            poz = uppercase[letter]
            poz = (key.alpha*poz+key.beta)%26
            ctext += inv_uppercase[poz]
        else:
            ctext += ptext[i]
    return ctext

def Affine_Dec(ptext, key):
    plen = len(ptext)
    ctext = ''
    for i in range (0,plen):
        letter = ptext[i]
        if letter in lowercase:
            poz = lowercase[letter]
            poz = (key.gamma*poz+key.theta)%26
            #print poz
            ctext += inv_lowercase[poz]
        elif letter in uppercase:
            poz = uppercase[letter]
            poz = (key.gamma*poz+key.theta)%26
            ctext += inv_uppercase[poz]
        else:
            ctext += ptext[i]
    return ctext

# key object for Affine cipher
# (alpha, beta) is the encryption key
# (gamma, theta) is the decryption key
class key(object):
    alpha=0
    beta=0
    gamma=0
    theta=0

# A simple example
# key.alpha = 3
# key.beta = 17
# key.gamma = modinv(key.alpha, 26) # you can compute decryption key from encryption key
# key.theta = 26-(key.gamma*key.beta)%26

# ptext = "Hello Crypto World"
# ctext = Affine_Enc(ptext, key)
# dtext = Affine_Dec(ctext, key)
# print("plaintext: ", ptext)
# print("ciphertext: ", ctext)
# print("plaintext: ", dtext)

# ------------------------------------------------------------------------------------------------------
# Question 1
print("\n--------------------------------------------------Question 1--------------------------------------------------")
key.alpha = 1
key.beta = 0
key.gamma = modinv(key.alpha, 26) # you can compute decryption key from encryption key
key.theta = 26-(key.gamma*key.beta)%26

ptext = "NLPDLC"

for i in range(26):
    print(Affine_Enc(ptext, key), "shift key:", 26 - key.beta)
    key.beta+=1

print("\nANSWER: CAESAR, shift key: 11\n")
# Answer: CAESAR, shift key: 11
# ------------------------------------------------------------------------------------------------------

# Question 2
print("\n--------------------------------------------------Question 2--------------------------------------------------")
def most_common_letter(text):
    text = text.replace(" ", "").lower()
    letter_counts = {}

    for letter in text:
        if letter.isalpha():  
            if letter in letter_counts:
                letter_counts[letter] += 1
            else:
                letter_counts[letter] = 1

    most_common = max(letter_counts, key=letter_counts.get)
    
    return letter_counts, most_common

ciphertext = "J gjg mxa czjq ayr arpa. J ulpa cxlmg ayerr ylmgerg rqrwrm hzdp ax gx ja hexmn."

letter_counts, common_letter = most_common_letter(ciphertext)
print('most common letter:', common_letter, letter_counts)
print('Possible plaintexts')
# We know that A --> T. This means that there are 12 possible (alpha,beta) pairs. Lets look at each of them
pairs = dict()
for alpha in range(26):
    if modinv(alpha,26) != None:
        beta = (26 - 19*alpha)%26
        pairs[alpha] = beta

        key.alpha = alpha
        key.beta = beta
        key.gamma = modinv(key.alpha, 26) # you can compute decryption key from encryption key
        key.theta = 26-(key.gamma*key.beta)%26

        print(Affine_Dec(ciphertext,key), ' alpha:', key.alpha, ' beta:', key.beta,  ' gamma:', key.gamma, ' theta:', key.theta)

print("\nplaintext: \"I did not fail the test. I just found three hundred eleven ways to do it wrong.\"")
print('alpha: 11  beta: 25  gamma: 19  theta: 19\n')
# plaintext: "I did not fail the test. I just found three hundred eleven ways to do it wrong.""  
# alpha: 11  beta: 25  gamma: 19  theta: 19
# ------------------------------------------------------------------------------------------------------

# ------------------------------------------------------------------------------------------------------

# Question 5
print("\n--------------------------------------------------Question 5--------------------------------------------------")

dict_q5 ={'A':0, 'B':1, 'C':2, 'D':3, 'E':4, 'F':5, 'G':6, 'H':7, 'I':8,
         'J':9, 'K':10, 'L':11, 'M':12, 'N':13, 'O':14, 'P':15, 'Q':16,
         'R':17, 'S':18,  'T':19, 'U':20, 'V':21, 'W':22, 'X':23, 'Y':24,
         'Z':25, '.':26, ' ':27, ',':28, '!':29}
inv_dict_q5 = {0:'A', 1:'B', 2:'C', 3:'D', 4:'E', 5:'F', 6:'G', 7:'H',
                 8:'I', 9:'J', 10:'K', 11:'L', 12:'M', 13:'N', 14:'O', 15:'P',
                 16:'Q', 17:'R', 18:'S', 19:'T', 20:'U', 21:'V', 22:'W', 23:'X',
                 24:'Y', 25:'Z', 26: '.', 27:' ', 28:',', 29:'!'}

ciphertext = "ZHOFC.BNZCLRZ WNJ.XGI.WMBDV.MEJ!GGYKGDZ ERGMWNJ.KDGD RSW"

print('Possible plaintexts')
countt = 0
for i in range(900):
    for j in range(900):
        if math.gcd(900,i) == 1:
            if (803*i + j)%900 == 562: 
                countt+=1        
                key.alpha = i
                key.beta = j
                key.gamma = modinv(key.alpha, 900) 
                key.theta = 900-(key.gamma*key.beta)%900
                plaintext = ""
                for l in range(len(ciphertext)//2):
                    poz = 30*dict_q5[ciphertext[2*l]] + dict_q5[ciphertext[2*l+1]]
                    poz = (key.gamma*poz+key.theta)%900
                    fl = poz//30
                    sl = poz%30

                    fl = inv_dict_q5[fl]
                    sl = inv_dict_q5[sl]
                    
                    plaintext = plaintext + fl + sl
                
                dot_counter = 0
                exclamation_counter = 0
                space_counter = 0

                for i in range(len(plaintext)):
                    if plaintext[i] == '.':
                        dot_counter +=1
                    if plaintext[i] == '!':
                        exclamation_counter +=1
                    if plaintext[i] == ' ':
                        space_counter+=1

                if dot_counter == 1 and space_counter > 4 and space_counter < 14:
                    print(key.alpha,key.beta,key.gamma,key.theta, plaintext)
                

print("\nAnswer: SING, GODDESS, OF THE ANGER OF ACHILLES, SON OF PELEUS.X")
print('alpha: 91  beta: 389  gamma: 811  theta: 421\n')

# ------------------------------------------------------------------------------------------------------
# Question 7
print("\n--------------------------------------------------Question 7--------------------------------------------------")
def countCoincidences(text,shift):
    counter = 0
    trash = "-"*shift

    copy1 = text + trash
    copy2 = trash + text

    for i in range(len(copy1)):
        if copy1[i] == copy2[i] and copy1[i].isalpha():
            counter+=1
    return counter 


mytext = "FNZ FFZZMLQQZVO GAXXH PZ UPU QXGIHU UY NWJXR AHBDLPOMK YOUPZM, VOZAYCD. J TGQH B XUIJJZM ARS XOAH, BZJ D JP AT GLWUTB LO EVDWF AL GRHUI. OKPGMC L NME IRU NKGLFHK DQ UTK JUEQX JI UTK PQJHKMVF, KKO L MABZ WIQ YOLDWE GLUFRZ OFMBZV BE ZCHZ AVZQ JZ YKUJZM. D OPHK OKF NRPH TWE, D OPHK NRNQ VZRQXK, RKPY UIH MABZV ZAA FQPI YJPFFOHHT IOOKPGZ FQPIOIJ XTE. D OPHK NRNQ MMHBF JZHEE JJQF NE HHO, FNJXHT O’QH MATB FFMYZG QQXCDQE ZJ KBHK ADJFN DQ UTKH, BFF LMRN ARY KBNOO ROQ’Y CHBDZ KUJLKN WIQS. CHSQ ZCHZ TGQH CDUPJIF ZCH TAAK IPD EJX, FMZ DW, JF CDOM PU TRV SUJG. JF’Y ALSEZ-MDUQ YJXQ, FNZB LZUR KPI ZJ PBWK DW IQXZ. L XMTO WP FXVYFX OI HVDUKH, BXEJVIM, O NKBXR NHU ALA ISAS CHSQ. GIG ZQZ D NOAC OKBF O VP PZRT JPUTB WP M MMDWQEVUE, NAO LU’E G HRTF VMHDUUPV HDGQHZMXY, WIMZ’N ZIMZ DW JE. VMHDUUPV BDK OKF PKVG UTGO OJQ ZCHSQ, KQHSK YOROQ UQHS FNZP TBKVNT AL NXDT HPUOUTB OJRK DQ UTK KDTF, UA VVON KDTEOJQBFK ADJFN DQ UTKDU XAXF, WIQOM WSGZC, WIQOM VUDABJMQ GIG UTKDU TOOZQDQ, ZCDU U QIRX U YCDMX LVOM AT OKF SXJXOP GIG LUYN WIAYZ VUATZV BZJ RHFB UQHS FNZP; UTUPJI U’S XROHOIFFP OI PZ TKVUU FNVW JF’Y GROS HZHO ZUOKJZM WXU M MMDWQEVUE. MTY L TTGGO OAZ RHFB LMRN PKNSBUX, WXU EOHSMK HZFBGYZ L TTGGO CQ NVSQK OI PZ FKVUT, U YCDMX YOHFB ST VPGR DQ FYUOLPZ. O GRWQ ZCH TFOXNZ XKVYFE OI VQDOIJ, UTK WOVQ YFB - UTGO’V BXR DW JE. OO’V OAZ V PBFZZU PR OIWFXRZFU AX GRHUI, DW’T XUQLOS CDWI ATZ’V JZYDGF, IOOK PZK’N VUASVFI."
tmp = ""

group1 = ""
group2 = ""
group3 = ""
group4 = ""
group5 = ""
group6 = ""

c = 0
for i in range(len(mytext)):
    if mytext[i].isalpha():
        tmp+=mytext[i]
        if c%5 == 0:
            group1+=mytext[i]
        if c%5 == 1:
            group2+=mytext[i]
        if c%5 == 2:
            group3+=mytext[i]
        if c%5 == 3:
            group4+=mytext[i]
        if c%5 == 4:
            group5+=mytext[i]
        c+=1


for i in range(26):
    print(i, ":", countCoincidences(tmp,i))
# Key length is probably 5 since number of coincedences are more when shift key is 5,10,15,20 and 25.

print(most_common_letter(group1))
# Q --> E, R --> F, O --> A; makes sense. shifted by 12

print(most_common_letter(group2))
# K --> E, O --> I, Z --> T; makes sense. shifted by 6

print(most_common_letter(group3))
# Z --> E, O --> T, D --> I; makes sense. shifted by 21

print(most_common_letter(group4))
# H --> E: shifted by 3

print(most_common_letter(group5))
# U --> E, F --> P, P --> Z; doesn't make sense since p and z are not frequent letters in English. Instead, try to decrypt the second common letter as 'E':
# F --> E, P --> O, U --> T; makes sense. shifted by 1
# KEY: (12, 6, 21, 3, 1)
#      (M   G  V   D  B)


key.alpha = 1
text_list = list(mytext)

d = 0
for i in range(len(mytext)):
    if text_list[i].isalpha():
        if d%5 == 0:
            key.beta = 26-12
            text_list[i] = Affine_Enc(str(mytext[i]),key)
        if d%5 == 1:
            key.beta = 26-6
            text_list[i] = Affine_Enc(str(mytext[i]),key)
        if d%5 == 2:
            key.beta = 26-21
            text_list[i] = Affine_Enc(str(mytext[i]),key)
        if d%5 == 3:
            key.beta = 26-3
            text_list[i] = Affine_Enc(str(mytext[i]),key)
        if d%5 == 4:
            key.beta = 26-1
            text_list[i] = Affine_Enc(str(mytext[i]),key)
        d+=1



modified_string = ''.join(text_list)
print('Anwer: key length: 5, key: \'MGVDB\'')
print('plaintext:',modified_string)
