print('=== Evaluación N°1 Programación y Redes Virtualizadas ===\n Integrantes: David Koch, Maximiliano Bobadilla')
nombre = input('Ingrese su nombre completo:')
seccion = input('Ingrese el codigo de su sección:')
sede = input('Ingrese el nombre de su sede:')

print('Bienvenido: ' + nombre + ' ,tu sección y sede son: ' + seccion, sede)

aclNum = int(input("Ingrese su numero de ACL IPV4: ")) 
if aclNum >= 1 and aclNum <= 99:
    print("Este es una ACL IPv4 estándar.") 
elif aclNum >=100 and aclNum <= 199:
    print("Este es una ACL IPv4 extendida") 
else:
    print("Esta ACL IPv4 no es extendida o estandar .")
