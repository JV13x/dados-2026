usuarios = {
    "usuario_01":{
        "nome":"carlos",
        "contato":{"email":"carlos@gmail.com","cidade":"petropolis"},
        "notas":[9.5,5.5,8.0]
    },
    "usuario_02":{
            "nome":"arlos",
            "contato":{"email":"arlos@gmail.com","cidade":"petropolis"},
            "notas":[9.5,7.5,8.5]
        }
}

print(usuarios["usuario_01"]["contato"]["email"])

print(usuarios.get("usuario_02").get("contato").get("email"))

usuarios["usuario_01"]["notas"].append(8.9)
print(usuarios["usuario_01"]["notas"])