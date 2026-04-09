import json

with open('myfile.json', 'r') as json_file:
    ourjson = json.load(json_file)


print("El token de acceso es: " + ourjson['access_token'])
print("El token caduca en " + str(ourjson['expires_in']) + " segundos.")
