import socket
t=input("enter ip address")
s=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
for p in range(120,140):
    try:
        res=s.connect((t,p))
        if not res:
            print(f"Connection established {p}")
    except:
        print(f"Connection refused at {p}")

