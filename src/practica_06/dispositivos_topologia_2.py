from netmiko import ConnectHandler

routers = [
    {
        "device_type": "cisco_ios_telnet",
        "host": "192.168.2.1",
        "username": "admin",
        "password": "admin",
        "secret": "admin",
        "port": 23,
    },
    {
        "device_type": "cisco_ios_telnet",
        "host": "192.168.2.2",
        "username": "admin",
        "password": "admin",
        "secret": "admin",
        "port": 23,
    }
]

for router in routers:
    try:
        conexion = ConnectHandler(**router)

        print("\nRouter conectado:", router["host"])

        resultado = conexion.send_command("show ip interface brief")
        print(resultado)

        conexion.disconnect()

    except Exception as error:
        print(f"Error al conectar con {router['host']}: {error}")