import random
import json

AMARELO  = '\033[33m'
AZUL     = '\033[34m'
VERDE    = '\033[32m'
VERMELHO = '\033[31m'
CIANO    = '\033[36m'
RESET    = '\033[0m'


class Status:
    def __init__(self, nome, hp, dano, xp, nivel ):
            self.nome = nome
            self.hp = hp
            self.hpmax = hp
            self.dano = dano
            self.xp = xp
            self.xpmax = 100
            self.nivel = nivel

inimigosfloresta = [
    Status('SLIME', 25, 3, 20, 1),
    Status('GLOBIN', 50, 7, 40, 1),
    Status('LOBO', 30, 10, 40, 1)
]

def salvar_jogo(player, arquivo="save.json"):
   dados = {
     "nome": player.nome,
     "hpmax": player.hpmax,
     "hp": player.hp,
     "dano": player.dano,
     "nivel": player.nivel,
     "xp": player.xp,
     "xpmax": player.xpmax,
    }
   with open(arquivo, "w", encoding="utf-8") as f:
       json.dump(dados, f, indent = 4, ensure_ascii= False)

def carregar_jogo(arquivo="save.json"):
    with open(arquivo, "r", encoding="utf-8") as f:
        dados = json.load(f)

        player = Status(
            dados["nome"],
            dados["hpmax"],
            dados["dano"],
            dados["xp"],
            dados["nivel"],
        )
        player.hp = dados["hp"]
        player.xpmax = dados["xpmax"]
        return player

print('Bem vindo')
try:
    player = carregar_jogo()
    print(f"Bem-vindo de volta, {player.nome} (Nível {player.nivel}).")
except FileNotFoundError:
    seunome = input("Digite o nome do seu player:").strip()
    player = Status(seunome, 100, 10, 0, 1)


def turno_inimigo(player, inimigos, ataque):
    if ataque:
        player.hp-=inimigos.dano
        print (f'\n!!!O INIMIGO TE ATACOU {inimigos.dano} DE DANO!!!')


def vila(player):
    print('=================================\n--- VOCÊ ESTÁ NA VILA ---')
    escolha = (input('IR PARA FLORESTA [1]| ACAMPAMENTO [2]| SAIR[3]').strip())
    if escolha == '1':
        return 'floresta'
    elif escolha == '2':
        return 'acampamento'
    return 'sair'

def acampamento(player):
    while True:
        print('\n--- VOCÊ ESTÁ NO ACAMPAMENTO---')
        escolha = (input('IR PARA FOGUEIRA [1]| SAIR [2]').strip())
        if escolha == '1':
            player.hp = player.hpmax
            print(f'{AZUL}VOCÊ RECUPEROU SUA VIDA{RESET}')
        elif escolha == '2':
            return 'vila'
        else:
            print('DIGITE 1 OU 2!!')

def floresta(player, inimigosfloresta):
    print ('\n--- VOCÊ ESTÁ NA FLORESTA---')

    inimigos = random.choice(inimigosfloresta)
    inimigos = Status(inimigos.nome, inimigos.hp, inimigos.dano, inimigos.xp, inimigos.nivel)
    print (f'\n~~~~{VERMELHO}UM INIMIGO APARECEU, {inimigos.nome}{RESET}~~~~')

    while player.hp > 0 and inimigos.hp > 0:
        acao =  (input('[1] ATACAR | DESVIAR [2] | POÇÃO [3]').strip())
        ataque = False

        if acao == '1':
             inimigos.hp -= player.dano
             print (f'\n---VOCÊ ATACOU E TIROU {player.dano} DE VIDA DO {inimigos.nome}---\n')
             ataque = True

        elif acao == '2':
            desvio = random.randint(1, 3)
            if desvio == 1:
                print ('VOCÊ DESVI0U')
                ataque = False
            elif desvio == 2:
                print('FALHA EM DESVIAR')
                ataque = True
            elif desvio == 3:
                print ('VOCÊ DESVI0U, E ATACOU DE VOLTA')
                ataque = False
                inimigos.hp -= player.dano

        elif acao == '3':
            print('VOCÊ CUROU UM POUCO DA SUA VIDA')
            int(player.hp * 1.2)
            if player.hp > player.hpmax:
                player.hp=player.hpmax
            ataque = True

        else:
            print('DIGITE ALGUMA DAS OPÇÔES')
            ataque = False

        xpganho = 0
        if inimigos.hp <= 0:
            ataque = False
            inimigos.hp = 0
            print (f'{AZUL}{inimigos.nome} MORREU{RESET}')


            if inimigos.nome == 'SLIME':
                xpganho = random.randint(20, 30)
                print (f'{AMARELO}*******VOCÊ GANHOU {xpganho} DE XP*******{RESET}')

            elif inimigos.nome in ('GLOBIN', 'LOBO'):
                xpganho = random.randint(30, 40)
                print (f'{AMARELO}*******VOCÊ GANHOU {xpganho} DE XP*******{RESET}')


            player.xp += xpganho
            while player.xp >= player.xpmax:
                player.nivel += 1
                player.xp -= player.xpmax
                player.dano = int(player.dano * 1.5)
                player.hpmax = int(player.hpmax * 1.5)
                player.xpmax = int(player.xpmax * 2)
                print ('VOCÊ SUBIU DE NÍVEL')
                print(f'SEU DANO AGORA É {int(player.dano)}, HP {int(player.hpmax)}')
            print(f'NIVEL {player.nivel}| XP:{player.xp}|{int(player.xpmax)}')

        turno_inimigo(player, inimigos, ataque)

        if player.hp <= 0:
            print(f'{VERMELHO}VOCÊ MORREU{RESET}')
            player.hp = 20
            return 'vila'

        print(f'~~~~~~ {player.nome} HP {int(player.hp)}/{int(player.hpmax)} | {inimigos.nome} HP {inimigos.hp}/{inimigos.hpmax} ~~~~~~ \n')

    while True:
        escolha = input('[1] CONTINUAR CAMINHANDO PELA FLORESTA, [2] VILA:')
        if   escolha == '1':
            return 'floresta'
        elif escolha == '2':
            return 'vila'
        else:
            print ('ESCOLHA 1 OU 2!!')

local = 'vila'

while local != 'sair':
    if local == 'vila':
        salvar_jogo(player)
        local = vila(player)
    if local == 'acampamento':
        local = acampamento(player)
    if local == 'floresta':
        local = floresta(player, inimigosfloresta)