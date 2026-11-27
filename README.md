### 

### \# Port Scanner

### 

### Port Scanner is a Python project I created to apply theory behind TCP/IP packets, the three-way handshake, common TCP ports, and the general workings of network mappers (e.g. Nmap).

### 

### \## About

### Port Scanner allows you to check for open TCP ports on a target, either by using a list of "standard" ports (Already integrated into the code) or by scanning a specific port.

### 

### \## Technologies

### 

### For this project I used:

### 

### \- \*\*Language:\*\* Python3

### \- \*\*Python Libraries:\*\* Argparse, Scapy

### 

### \## Getting Started

### 

### 

### 

### \### Prerequisites

### 

### Make sure you have installed:

### 

### \- \*\*Python\*\*

### \- \*\*Scapy\*\*

### 

### \### How to install Python \& Scapy

### 

### How to install Python:

### 

### Go to: https://python.org/downloads

### 

### How to install Scapy:

### ```bash

### python3 -m pip install scapy

### ```

### &#x20;

### 

### \## Installation

### 

### 1\. Clone the repository:

### 

### &#x20;  ```bash

### &#x20;  git clone https://github.com/Christian-Lancini/PortScanner

### &#x20;  ```

### 

### 2\. Navigate to the project directory.

### 

### 3\. Run it

### &#x20;  ```bash

### &#x20;  python3 main.py --ip IP --port PORT

### &#x20;  ```

### &#x20;  Entering a port is optional, if you do not give one, the program will automatically scan the most common ports.

### 

### 

### \## Project Structure

### 

### ```text

### PortScanner/

### │

### ├── main.py

### │

### ├── utils/

### │     ├── \_\_init\_\_.py

### │     ├── portScanner.py

### │

### ├── README.md

### 

### ```

### 

### \## Example of use

### 

### ```bash

### 

### > python3 main.py --ip 127.0.0.1

### &#x20;

### 

### 

### &#x20;       ██████╗  ██████╗ ██████╗ ████████╗    ███████╗ ██████╗ █████╗ ███╗   ██╗███╗   ██╗███████╗██████╗

### &#x20;       ██╔══██╗██╔═══██╗██╔══██╗╚══██╔══╝    ██╔════╝██╔════╝██╔══██╗████╗  ██║████╗  ██║██╔════╝██╔══██╗

### &#x20;       ██████╔╝██║   ██║██████╔╝   ██║       ███████╗██║     ███████║██╔██╗ ██║██╔██╗ ██║█████╗  ██████╔╝

### &#x20;       ██╔═══╝ ██║   ██║██╔══██╗   ██║       ╚════██║██║     ██╔══██║██║╚██╗██║██║╚██╗██║██╔══╝  ██╔══██╗

### &#x20;       ██║     ╚██████╔╝██║  ██║   ██║       ███████║╚██████╗██║  ██║██║ ╚████║██║ ╚████║███████╗██║  ██║

### &#x20;       ╚═╝      ╚═════╝ ╚═╝  ╚═╝   ╚═╝       ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝

### 

### 

### 

### 

### 

### Scanning...

### IP:  127.0.0.1

### 

### PORT: 21          SERVICE: FTP            STATE: CLOSED

### PORT: 22          SERVICE: SSH            STATE: CLOSED

### PORT: 23          SERVICE: TELNET         STATE: CLOSED

### PORT: 25          SERVICE: SMTP           STATE: CLOSED

### PORT: 53          SERVICE: DNS            STATE: CLOSED

### PORT: 80          SERVICE: HTTP           STATE: CLOSED

### PORT: 110         SERVICE: POP3           STATE: CLOSED

### PORT: 443         SERVICE: HTTPS          STATE: CLOSED

### PORT: 445         SERVICE: SMB            STATE: CLOSED

### PORT: 1521        SERVICE: ORACLE         STATE: CLOSED

### PORT: 3306        SERVICE: MYSQL          STATE: CLOSED

### PORT: 3389        SERVICE: RDP            STATE: CLOSED

### PORT: 8080        SERVICE: HTTP PROXY     STATE: CLOSED

### PORT: 8443        SERVICE: HTTPS ALT      STATE: CLOSED

### ```

### 

### \[!] In the case that the program returns the error "PermissionError: \[Errno 1] Operation not permitted".

### If you are on Linux, use sudo:

### 

### ```bash

### &#x20;   > sudo python3 main.py --ip 127.0.0.1

### ```

### 

### On Windows, run as administrator.

### 

\## Future improvements



I will add a check on the IP addresses to verify that they are correct.







### \## Contact

### 

### \*\*Author:\*\* Christian Lancini

### 

### \- GitHub: \[@Christian-Lancini](https://github.com/Christian-Lancini/)

### \- Email: chrilanci00@gmail.com

