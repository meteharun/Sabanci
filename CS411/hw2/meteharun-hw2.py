import math
import random
import warnings
import sympy

def phi(n):
    amount = 0
    for k in range(1, n + 1):
        if math.gcd(n, k) == 1:
            amount += 1
    return amount

def gcd(a, b):
    """Calculate the Greatest Common Divisor of a and b.

    Unless b==0, the result will have the same sign as b (so that when
    b is divided by it, the result comes out positive).
    """
    while b:
        a, b = b, a%b
    return a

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
      
small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
                53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109,
                113]

def check_small_primes(p):
    for i in small_primes:
        if p%i==0:
            return -1
    return 1
    
def random_prime(lower_bound, upper_bound):
    warnings.simplefilter('ignore')
    chck = False
    while chck == False:
        p = random.randrange(lower_bound, upper_bound)
        if p < 10000:
            chck = sympy.isprime(p)    
        elif check_small_primes(p) == 1:
            chck = sympy.isprime(p)
    warnings.simplefilter('default')    
    return p



print("\n---------------------------Question 1-----------------------------------------------------------------------")

def getElements(n):
    elements = []
    for i in range(n):
        if(gcd(i,n)==1):
            elements.append(i)
    return elements


def getGenerators(n,t=0):
    elements = getElements(n)
    generators = []

    for i in range(len(elements)):
        element = elements[i]

        check = True

        if t == 0:
            t = len(elements)

        for x in range(1,t):
            if (element**x)%n == 1:
                check = False
            
        if check and (element**t)%n == 1:
            generators.append(element)
    return generators

def getSubGenerators(n,t):
    elements = getElements(n)
    generators = []

    for i in range(len(elements)):
        element = elements[i]

        check = True
        for x in range(1,t):
            if (element**x)%n == 1:
                check = False
            
        if check and (element**t)%n == 1:
            generators.append(element)
    return generators





n = 142
t = 7
elements = getElements(n)
print("answer of part a:",len(elements))

generators = getGenerators(n)
print("All multiplicative genrerators:",generators)

subgenerators = getGenerators(n,t)
print("All subgenerators with order of 7:",subgenerators)





print("------------------------------------------------------------------------------------------------\n\n")







print("\n---------------------------Question 2-----------------------------------------------------------------------")

def big_number_to_unicode_string(big_number):
    # Break down the big number into smaller chunks
    chunks = [big_number >> (8 * i) & 0xFF for i in range((big_number.bit_length() + 7) // 8)]

    # Convert each chunk to a Unicode character and join them into a string
    unicode_string = ''.join([chr(chunk) for chunk in chunks])
    
    return unicode_string








e = 989149591012335038092490463473488893836716720313109064581098340614255846507500220341162971443513901817204297819409683393014134563585010322273420740323604993637552198281159150635727705394720080801590471820869877469886214423196715354020559080897023387012878583577472189709805068501673242052177791153628624913066618829174343002151669006029457651375189050732703862891789216536710815199130801509096361497100546744011123999276539847465420354426784941546391673264537475527010012733505374022031558288502152078674893920501577875173691628154693086934144280617609902152771775930749473019068030596246101445525436820777928076339
c = 13584890383267444041437331628650257615028916136771095173304093951840399581301978544654557991623173701331079861583127630811542026396960415884542736245634489933872365706168133757266849477128281289739703700794050047300125801293312981553606508153295372735615235136203176523905574725401458027066194782445932593017597562880606987382183064721445263927173797680221444148782457496741143332968383286034444215237290503576551324895789755612248260809647315072796012532354345388237650706170988418120664183689444835832420863195288249491137507589574401124558038802541923098194279035525994877267049672068346463390223446305095632848740
p = 163812632438116402334651955238877888051471698595800699322979615035703105353498598900017754479082745390305183480326386193928762023006697325502630355995540302095536983747674239699082775937971908945314983176639634719523082664655125286220339981282043117576435108592265744474672826334454420325847233209118053745479
q = 167991311406281829893277907517380926743297770437237817698088843729837413680407121035993724942424328049100226903066919418963576739130754375674323262394889417412537943169688299724092631996519692955388293697048331540030669504591419100438660952486903606581569836090930608369486871356825028654569386086674053846173
n = p*q

if(sympy.isprime(p) and sympy.isprime(q)):
    print("p and q are primes. Thus, phi(n) = (p-1)x(q-1)")

phi_n = (p-1)*(q-1)
e_inv = modinv(e,phi_n)
d = e_inv%phi_n

m = pow(c,d,n)
print("m:",m)

#Copied the line below from online sources since I couldn't convert it to Unicode by myself.
unicode_msg = ''.join(chr((m >> (8 * i)) & 0xFF) for i in range((m.bit_length() + 7) // 8))[::-1]
print("message:",unicode_msg)


print("------------------------------------------------------------------------------------------------\n\n")


print("\n---------------------------Question 3-----------------------------------------------------------------------")
from Crypto.Cipher import Salsa20
import random


def printPossiblePlaintexts(key, nonce, ciphertext,numlist,c):

    if(len(numlist) == 1):
        ciphertext_ = ciphertext[numlist[0]:]
    else:
        ciphertext_ = "sfsdfd"
    
    cipher = Salsa20.new(key, nonce=nonce)
    dtext = cipher.decrypt(ciphertext_)
    try:
        print( "decoded text of ciphertext",c,": ", dtext.decode('UTF-8'), str(8 - numlist[0]), "missing bytes")
    
    except UnicodeDecodeError:
        pass
        



ciphertext1 = b'1U\xe0N\xb6\x8c\x19<H\xac\x1f]bm\x0f\xe8\xe9z\xfe*\xad\xaa\x8e@\x81\x8fE\xcfBe\xd0\x96\xe0\x08t\xef\t\x9bg(\x86`/ 8_\xcc\xdbF\xde\x13w\xb1e\xec\x92Au\xfd\xea\xbeU\xf1\xda \xb1\xc5D\xb1\xf9\x9as\xd9?{z \x90R[\xee\xe0XLv=\xd9\x10jN\xdc\x87\x82\xdfO%Z\xb7P'
ciphertext2 = b'N\x0e\xb6^\xccU\xe0\x8b\x1e4\r\xbd\x1eJc|\x03\xb8\xe8|\xfd,\xb0\xb2\x8bK\xc6\xc6_\x81U\x7f\xd4\x86\xa9\x13w\xff\t\x9fa{\x85!(;%\x11\xcd\x94]\xdd\x13l\xbb0\xf5\x8fKn\xf5\xe4'
ciphertext3 = b'\xccU\xe0N\x0e\xb6^1\x99\x1fy\r\xb2\x06Jcm\x0f\xf1\xe83\xf1i\xb4\xbf\x90V\xce\x88\x16\x98^b\x91\x8a\xa1\x02;\xf7H\x92w{\x93,-o8\x17\xcf\x94D\xdb@z\xbf{\xfb\x92\x04m\xf3\xab\xab\x1b\xf6\x9b7\xfe\xd2\x01\xf0\xe6\x9e7\xc8ww4e\x90\x01D\xee\xe1ULh9\xd9\x11jW\xdc\x95\x84\x9aE.\x1b'



secret = 14192977154127950076
key = secret.to_bytes(32, byteorder='big')
print("key:",key)



ctext_nonce = ciphertext3[:8]
ciphertext3_ = ciphertext3[8:]
print("ctext_nonce:",ctext_nonce)
cipher = Salsa20.new(key, nonce=ctext_nonce)
dtext = cipher.decrypt(ciphertext3_)

print("decoded text of ciphertext3: ", dtext.decode('UTF-8'))


# ciphertext2_ = ciphertext2[7:]
# cipher = Salsa20.new(key, nonce=ctext_nonce)
# dtext = cipher.decrypt(ciphertext2_)
# print("decoded text of ciphertext2: ", dtext.decode('UTF-8'))



# ciphertext1_ = ciphertext1[5:]
# cipher = Salsa20.new(key, nonce=ctext_nonce)
# dtext = cipher.decrypt(ciphertext1_)
# print("decoded text of ciphertext1: ", dtext.decode('UTF-8'))


for i in range(10):
    print(printPossiblePlaintexts(key,ctext_nonce,ciphertext1,[i],1))
    print(printPossiblePlaintexts(key,ctext_nonce,ciphertext2,[i],2))



print("------------------------------------------------------------------------------------------------\n\n")




print("\n---------------------------Question 4-----------------------------------------------------------------------")


def findMultipleSolutions(a,b,n,ebob):
    a //= ebob
    b //= ebob
    n //= ebob

    tmp1, a_inv, tmp2 = egcd(a,n)
    a_inv = a_inv % n
    x = (b * a_inv) % n

    solutions = []

    for i in range(ebob):
        solutions.append('{:.0f}'.format(x + i*n))

    print("Solutions:", solutions)

def findSolutions(mylist,letter):
    print("Part " + letter + ")")

    n = mylist[0]
    a = mylist[1]
    b = mylist[2]

    ebob, a_inv, tmp = egcd(a,n)

    if(ebob == 1):
        a_inv = a_inv % n
        x = (b * a_inv) % n
        print("GCD is "+str(ebob)+". Solution x=", x)
    else:
        print("GCD is "+str(ebob) +". There is either no solution or exactly "+str(ebob)+" solutions.")
        if(b%ebob):
            print(str(ebob) + " doesn't divide "+ str(b) + ". There is no solution." )
        else:
            print(str(ebob) + " divides "+ str(b) + ". There are exactly " +str(ebob)+ " solutions." )
            findMultipleSolutions(a,b,n,ebob)
    print()

a = [2163549842134198432168413248765413213216846313201654681321666,790561357610948121359486508174511392048190453149805781203471,789213546531316846789795646513847987986321321489798756453122]
b = [3213658549865135168979651321658479846132113478463213516854666,789651315469879651321564984635213654984153213216584984653138,798796513213549846121654984652134168796513216854984321354987]
c = [5465132165884684652134189498513211231584651321849654897498222,654652132165498465231321654946513216854984652132165849651312,987965132135498749652131684984653216587986515149879613516844]
d = [6285867509106222295001894542787657383846562979010156750642244,798442746309714903987853299207137826650460450190001016593820,263077027284763417836483408268884721142505761791336585685868]


findSolutions(a,"a")
findSolutions(b,"b")
findSolutions(c,"c")
findSolutions(d,"d")



print("------------------------------------------------------------------------------------------------\n\n")


print("\n---------------------------Question 5-----------------------------------------------------------------------")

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

def periodOfPolynomials(polynomial,name):
    length = 256
    print ("\nLFSR:",name)
    L = len(polynomial)-1
    C = [0]*(L+1)
    S = [0]*L

    for i in range(len(polynomial)):
        C[i] = polynomial[i]

    for i in range(0,L):            # for random initial state
        S[i] = random.randint(0, 1)
    print ("Initial state: ", S) 

    keystream = [0]*length
    for i in range(0,length):
        keystream[i] = LFSR(C, S)

    period = FindPeriod(keystream)

    print ("First period: ", period)
    if(period == (2**(L))-1):
        print("Maximum period was generated since " + str(period) + " = (2^"+ str(L)+ ")-1.")
    else:
        print("Maximum period was not generated. It should have been",2**L -1)


p1 = [1,1,0,1,0,1,0,1]
p2 = [1,0,1,0,0,1,1]
p3 = [1,1,0,1,1,1]

periodOfPolynomials(p1,"p1")
periodOfPolynomials(p2,"p2")
periodOfPolynomials(p3,"p3")

print("------------------------------------------------------------------------------------------------\n\n")




print("\n---------------------------Question 6-----------------------------------------------------------------------")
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



def isPredictable(x,name):
    length = len(x)
    bm_length = BM(x)[0]
    expected_length = int(length/2 + 2/9)

    print("Sequence:",name)
    print("Length:",length, "Expected Length ~",expected_length,"BM length:",bm_length)

    if bm_length < 0.9*expected_length:
        print("Predictable\n") 
    else:
        print("Not predictable\n" )


x1 = [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0,1, 0, 1, 0, 1, 1, 0]
x2 = [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0,1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 0]
x3 = [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1,1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 0,0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1]

isPredictable(x1,"x1")
isPredictable(x2,"x2")
isPredictable(x3,"x3")

print("------------------------------------------------------------------------------------------------\n\n")




print("\n---------------------------Question 7-----------------------------------------------------------------------")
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

def xor(plaintext, ciphertext):
    keystream = [int(plaintext[i]) ^ int(ciphertext[i]) for i in range(len(plaintext))]
    return keystream

ctext = [0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0,0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1,1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1,0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1,0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 0,0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0,0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0,0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1,1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0,0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0,1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 1,1, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 0, 1, 1, 0, 1, 1, 1, 1,1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0,1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0,0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 0,0, 1, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 1, 0,1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1,0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1,0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0,1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1, 0, 1, 1, 1]

erkay_cipher = ctext[len(ctext)-77:]
erkay_plain = ASCII2bin("Erkay Savas")
print("plain:",erkay_plain)
print("cipher:",erkay_cipher)

keystream = xor(erkay_plain,erkay_cipher)
print("key:",keystream)

print ("First period: ", FindPeriod(keystream))
L,C = BM(keystream)
print("L:",L)
print("C:",C)

def lfsr_shift(state, polynomial):
    feedback = 0
    for i in range(len(state)):
        feedback ^= int(state[i]) & int(polynomial[i])
    state = state[1:] + str(feedback)
    return state





print("------------------------------------------------------------------------------------------------\n\n")