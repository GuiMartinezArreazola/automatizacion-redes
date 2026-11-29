
# Practica 06 - Topologia 2

## Objetivo
Crear una topologia de red en GNS3 con dos routers conectados
a un switch y utilizar Python para realizar automatizacion de red.

## Dispositivos utilizados
- Router R1
- Router R2
- Switch Ethernet
- NAT
- Network Automation

## Configuracion de R1
- Hostname: R1
- IP: 192.168.2.1
- Mascara: 255.255.255.0
- Interfaz: GigabitEthernet0/0

## Configuracion de R2
- Hostname: R2
- IP: 192.168.2.2
- Mascara: 255.255.255.0
- Interfaz: GigabitEthernet0/0

## Conectividad
Se realizo una prueba de ping entre R2 y R1.
Se obtuvo un resultado de 80% de respuestas exitosas.

## Automatizacion con Python
Se crearon scripts para:
- Configurar R1
- Configurar R2
- Consultar informacion de los routers
- Mostrar informacion general de la practica

## Archivos creados
- topologia_2_routers.py
- topologia_2_r2.py
- dispositivos_topologia_2.py
- main_topologia_2.py

## Conclusion
En esta practica se creo una topologia en GNS3 utilizando dos routers
y un switch. Se configuraron las direcciones IP y se comprobo la
comunicacion entre ambos routers mediante ping. Tambien se crearon
archivos en Python para practicar la automatizacion de dispositivos
de red.
