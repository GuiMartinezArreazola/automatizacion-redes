from netmiko import ConnectHandler
from datetime import datetime

routers = {
    "R1": "192.168.3.1",
    "R2": "192.168.3.2",
    "R3": "192.168.3.3"
}

print("================================")
print(" PRACTICA 06 - TOPOLOGIA 3")
print(" AUTOMATIZACION DE REDES")
print("================================")

print("\nRouters de la topologia:")
for router, ip in routers.items():
    print(f"{router}: {ip}")

print("\nFecha de ejecucion:")
print(datetime.now())

print("\nTopologia de 3 routers registrada correctamente.")