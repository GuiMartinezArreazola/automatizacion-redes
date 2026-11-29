from netmiko import ConnectHandler

router = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.1.1",
    "username": "admin",
    "password": "admin",
    "secret": "admin",
    "port": 23,
    "timeout": 20,
    "auth_timeout": 20,
    "banner_timeout": 20,
}

try:
    conexion = ConnectHandler(**router)

    print("Conectado al router R1")

    comandos = [
        "hostname R1",
        "interface GigabitEthernet0/0",
        "ip address 192.168.1.1 255.255.255.0",
        "no shutdown",
        "exit"
    ]

    conexion.send_config_set(comandos)

    print("Configuracion realizada correctamente")

    resultado = conexion.send_command("show ip interface brief")
    print(resultado)

    conexion.disconnect()

except Exception as error:
    print("Error de conexion:", error)