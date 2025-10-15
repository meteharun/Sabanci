import requests


API_URL = 'http://harpoon1.sabanciuniv.edu:9999'

def ResetIK(rcode):
    mes = {'ID':27979, 'RCODE': rcode}
    print("Sending message is: ", mes)
    response = requests.delete('{}/{}'.format(API_URL, "ResetIK"), json = mes)		
    print(response.json())
    if((response.ok) == False): return False
    else: return True
    
ResetIK(input("Code: "))