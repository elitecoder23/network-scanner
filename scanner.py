# This is the main file 

import socket # Networking library 


host = "scanme.nmap.org"


for i in range(1, 1024):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    port_result = sock.connect_ex((host, i))
    if port_result == 0:
        print(f"Port number  {i} is open!")
    sock.close()
    



