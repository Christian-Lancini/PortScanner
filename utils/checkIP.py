import string

def checkIP(ip):
    # Check the length 
    if(len(ip) < 7 or len(ip) > 15):
        print("[INVALID IP] IP is too short/long.")
        exit()
    
    # Check the number of dots
    nDots = 0
    for char in ip:
        if (char == '.'):
            nDots += 1

    if (nDots != 3):
        print("[INVALID IP] IP containing an invalid number of dots. ")
        exit()
    
    # Check the octets

    octets = ip.split(".")

    for octet in octets:
        if (int(octet) < 0 or int(octet) > 255):
            print("[INVALID IP] IP goes to 0-255.0-255.0-255.0-255 ")
            exit()
        




