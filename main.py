import argparse
from utils.portScanner import fullScan, portScan

parser = argparse.ArgumentParser()

parser.add_argument('-i', '--ip', required=True, help="Insert the IP that you want to scan.")
parser.add_argument('-p', '--port', help="Insert the port that you want to scan.")

args = parser.parse_args()

ip = args.ip
port = args.port


def start():
    print(""" 

        ██████╗  ██████╗ ██████╗ ████████╗    ███████╗ ██████╗ █████╗ ███╗   ██╗███╗   ██╗███████╗██████╗ 
        ██╔══██╗██╔═══██╗██╔══██╗╚══██╔══╝    ██╔════╝██╔════╝██╔══██╗████╗  ██║████╗  ██║██╔════╝██╔══██╗
        ██████╔╝██║   ██║██████╔╝   ██║       ███████╗██║     ███████║██╔██╗ ██║██╔██╗ ██║█████╗  ██████╔╝
        ██╔═══╝ ██║   ██║██╔══██╗   ██║       ╚════██║██║     ██╔══██║██║╚██╗██║██║╚██╗██║██╔══╝  ██╔══██╗
        ██║     ╚██████╔╝██║  ██║   ██║       ███████║╚██████╗██║  ██║██║ ╚████║██║ ╚████║███████╗██║  ██║
        ╚═╝      ╚═════╝ ╚═╝  ╚═╝   ╚═╝       ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝
                                                                                        

          """)


    print("\n")

    print("Scanning...")
    
    if(len(ip) < 7 or len(ip) > 15):
        print("Invalid IP.")
        exit()

    if port == None:
        fullScan(ip)
    else:
        portScan(ip, port)


if __name__ == '__main__':
    start()
