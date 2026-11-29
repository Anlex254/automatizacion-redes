import sys
import time
import termios
import getpass
import telnetlib

# Limpia el búfer de entrada para evitar saltos de línea residuales de la terminal
time.sleep(0.2)
termios.tcflush(sys.stdin, termios.TCIFLUSH)

HOST = "192.168.37.10"
user = input("Enter your remote account: ").strip()

time.sleep(0.2)
termios.tcflush(sys.stdin, termios.TCIFLUSH)
password = getpass.getpass("Password: ")

time.sleep(0.2)
termios.tcflush(sys.stdin, termios.TCIFLUSH)
enable_password = getpass.getpass("Enable password: ")

# Establece la conexión Telnet con el router R1
tn = telnetlib.Telnet(HOST)

tn.read_until(b"Username: ")
tn.write(user.encode('ascii') + b"\n")

if password:
    tn.read_until(b"Password: ")
    tn.write(password.encode('ascii') + b"\n")

# Ingresa a modo privilegiado y aplica configuración de Loopbacks y OSPF
tn.write(b"enable\n")
tn.write(enable_password.encode('ascii') + b"\n")
tn.write(b"conf t\n")
tn.write(b"int loop 0\n")
tn.write(b"ip address 1.1.1.1 255.255.255.255\n")
tn.write(b"int loop 1\n")
tn.write(b"ip address 2.2.2.2 255.255.255.255\n")
tn.write(b"router ospf 1\n")
tn.write(b"network 0.0.0.0 255.255.255.255 area 0\n")
tn.write(b"end\n")
tn.write(b"exit\n")

# Muestra en consola toda la salida ejecutada en el dispositivo
print(tn.read_all().decode('ascii'))