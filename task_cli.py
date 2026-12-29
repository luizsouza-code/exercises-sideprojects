import sys
import json


def savetask(lista, arquivo="save.json_task"):
   with open(arquivo, "w", encoding="utf-8") as f:
        json.dump(lista, f, indent = 4, ensure_ascii= False)

def loadtask(arquivo="save.json_task"):
    with open(arquivo, "r", encoding="utf-8") as f:
        lista = json.load(f)
        return lista


def add(lista):
    try:
        lista.append(sys.argv[2])
        print('Item armazenado')
    except IndexError:
        print('item inexistente')


def remove(lista):
    try:
        indice = sys.argv[2]
        indice = int(indice)
        lista.pop(indice)
        print('Item removido')
    except (IndexError, ValueError):
        print('erro')

def show(lista):
    if not lista:
        print('Sua lista está vazia')
        return
    else:
        for indice, item in enumerate(lista):
            print(indice, '-', item)

lista = loadtask()
if sys.argv[1] == 'show':
    show(lista)
elif sys.argv[1] == 'remove':
    remove(lista)
    savetask(lista)
elif sys.argv[1] == 'add':
    add(lista)
    savetask(lista)


