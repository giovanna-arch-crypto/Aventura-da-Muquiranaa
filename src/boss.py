dialogosP = [
#dialogo1
[
    "a) Seu mercado é muito é FALIDO",
    "b) O CLIENTE SEMPRE TEM RAZÃO!!!!!!!!",
    "c) EU VOU CHAMAR A POLÍCIA AGOURAMMM"
]
,
#dialogo2
[
    "1. Você não manda em mim >:(",
    "2. EU VOU QUEBRAR É A SUA CARA",
    "3. Cadê a regra que eu não tô vendo?"
]
,
#dialogo3 
[
    "1. VOCÊ ME CHAMOU DE QUEE??? REPETE",
    "2. diferente de você, eu tenho consciência do meu DINHERO",
    "3. SOU MUQUIRANA RAIZ, ME RESPEITE"
]
,
#dialogo4 
[
    "1. QUEM PRECISA DE CASA QUANDO A RUA É DE GRAÇA?",
    "2. SE TU NÃO SABE COMO CUIDAR DOS SEUS CLIENTES, ERA MELHOR TER FECHADO ESSA LOJA!",
    "3. você tá me chamando de POBRE??!!!"
]
,
#dialogo5 
[
    "1. [rosnar]",
    "2. [fugir com as compras]",
    "3. e eu vou tacar fogo nessa sua loja imunda" 
]
]

dialogosB = [
    "A regra do mercado é usar, no máximo, 10 cupons, NÃO É PRA USAR ESSA QUANTIDADE!!",
    "Você não pode quebrar a regra do mercado!!",
    "Se você veio pra cá pra ser mão de vaca, veio pro canto errado!",
    "Se você tá dura, era melhor ter ficado em casa!",
    "Você é louca! Eu vou chamar a polícia!!!"
]
#fundo boss final
backgroundBoss = pygame.image.load("Aventura-da-muquiranaa/assets/backgrounds/gerente-bravo.jpg")
backgroundBoss = pygame.transform.scale(
    backgroundBoss,
    (800, 600)
)

#cores
preto = (0, 0, 0)
vermelho = (180, 30, 30)

sla = {
    "opcoes": ["1", "2", "3"],
    "selecionado": 0,
}
from vida import Sistema_Vida, Sistema_Vida_Boss
import random
situação = True
dano = False
vidas = [3,3] #o primeiro é do player, o segundo é do boss
def Sistema_Boss_Fight():
    i = 0
    while situação != False or vidas[1] != 0:
        resposta = 0
        rollP = random.randint(1, 20) #rolagem do player
        rollB = random.randint(1,20) #rolagem do boss
        if rollP == rollB:
            rollP = random.randint(1, 20)
            rollB = random.randint(1,20)
        if rollP > rollB:
            print(dialogosB[i])
            print(dialogosP[i])
            resposta = int(input("Digite 1, 2 ou 3 para escolher a resposta:"))
            print(dialogosP[i][resposta])
            vidas[2] = Sistema_Vida_Boss(vidas[1])
        else:
            print(dialogosB[i])
            vidas[1] = Sistema_Vida(vidas[0])
        i += 1
def desenhar_boss():
    tela.blit(backgroundBoss, (0,0))