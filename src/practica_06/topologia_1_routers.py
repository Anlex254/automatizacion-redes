import sys
import time
import termios
import getpass
import telnetlib

time.sleep(0.2)
termios.tcflush(sys.stdin, termios.TCIFLUSH)

HOST = "192.168.37.10"
user = input("Enter your remote account: ").strip()
time.sleep(0.2)
termios.tcflush(sys.stdin, termios.TCIFLUSH)
password = getpass.getpass("Password: ")
time.sleep(0.2)
termios.tcflush(sys.stdin, termios.TCIFLUSH)
enable_pass = getpass.getpass("Enable password: ")

tn = telnetlib.Telnet(HOST)

tn.read_until(b"Username: ")
tn.write(user.encode('ascii') + b"\n")
if password:
    tn.read_until(b"Password: ")
    tn.write(password.encode('ascii') + b"\n")

tn.write(b"enable\n")
tn.write(enable_pass.encode('ascii') + b"\n")
tn.write(b"configure terminal\n")
tn.write(b"hostname R1-CORE\n")
tn.write(b"interface GigabitEthernet0/1\n")
tn.write(b"description Enlace hacia R2\n")
tn.write(b"ip address 10.0.0.1 255.255.255.252\n")
tn.write(b"no shutdown\n")
tn.write(b"end\n")

tn.write(b"terminal length 0\n")
tn.write(b"show ip interface brief\n")
tn.write(b"exit\n")

print(tn.read_all().decode('ascii'))