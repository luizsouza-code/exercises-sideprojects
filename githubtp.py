import requests

usuario = "torvalds"
requisicao = requests.get(f"https://api.github.com/users/{usuario}").json()
idusuario = requisicao['id']
print (f'{idusuario}')
