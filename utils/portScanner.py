from scapy.all import *

ports = {
        21: "FTP", 
        22: "SSH", 
        23: "TELNET",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        443: "HTTPS",
        445: "SMB",
        1521: "ORACLE",
        3306: "MYSQL",
        3389: "RDP",
        8080: "HTTP PROXY",
        8443: "HTTPS ALT"
}   

def checkState(packet, port, service):
    if packet == None:
        state = "FILTERED"
        print(f"PORT: {port:<8}    SERVICE: {service:<12}   STATE: {state:<12}")
    elif packet[TCP].flags == "SA":
        state = "OPEN"
        print(f"PORT: {port:<8}    SERVICE: {service:<12}   STATE: {state:<12}")
    elif packet[TCP].flags == "RA":
        state = "CLOSED"
        print(f"PORT: {port:<8}    SERVICE: {service:<12}   STATE: {state:<12}")
    else:
        state = f"[FLAG TCP] {packet[TCP].flags}"
        print(f"PORT: {port:<8}     SERVICE {service:<12}   STATE: {state:<12}")
        

def portScan(ip, p):
    
    port = int(p)
    packet = sr1(IP(dst=ip) / TCP(sport=100, dport=port, flags='S'), timeout=3, verbose=0)
    
    print("IP: ", ip, "\n")
    if port not in ports:
        ports[port] = "UNDEFINED"
    
    checkState(packet, port, ports[port])


def fullScan(ip):
    print("IP: ", ip, "\n")

    for port in ports:
        packet = sr1(IP(dst=ip) / TCP(sport=100, dport=port, flags='S'), timeout = 3, verbose = 0)
        
        checkState(packet, port, ports[port])
        
