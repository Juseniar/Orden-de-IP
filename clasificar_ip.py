import ipaddress

# Lista de direcciones IP para clasificar
ips = [
    "192.168.1.1",
    "10.0.0.5",
    "172.20.10.8",
    "172.16.5.4",
    "192.168.100.20",
    "8.8.8.8",
    "1.1.1.1",
    "190.24.12.5",
    "200.13.45.100",
    "45.67.89.10"
]

#Ordenar la lista de IPs
ips.sort(key=ipaddress.ip_address, reverse=True)

print ("Método 1: Clasificación de IPs:")

#Recorrer cada IP de la lista
for ip in ips:

    direccion = ipaddress.ip_address(ip)

    #Rango privado clase A: 10.0.0.0 - 10.255.255.255
    if ip.startswith("10."):
        print(ip, "-> IP Privada")

    #Rango privado clase C: 192.168.0.0 - 192.168.255.255
    elif ip.startswith("192.168."):
        print(ip, "-> IP Privada")

    #Rango privado clase B: 172.16.0.0 - 172.31.255.255
    elif ip.startswith("172."):
        segundo = int(ip.split(".")[1])

        #Verificar si el segundo octeto está en el rango de 16 a 31
        if segundo >= 16 and segundo <= 31:
            print(ip, "-> IP Privada")
        else:
            print(ip, "-> IP Pública")

    #Cualquier otra IP que no esté en los rangos anteriores se considera pública
    else:
        print(ip, "-> IP Pública")

print ("\n--- Método 2: Usando Librería ipaddress ---")
#Recorrer cada IP de la lista
for ip in ips:
    direccion = ipaddress.ip_address(ip)

    #Verificar si la dirección IP es privada o pública
    if direccion.is_private:
        print(ip, "-> IP Privada")
    else:
        print(ip, "-> IP Pública")