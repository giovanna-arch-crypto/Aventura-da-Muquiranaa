dialogosP = [
[
    "a) Seu mercado é muito é FALIDO",
    "b) O CLIENTE SEMPRE TEM RAZÃO!!!!!!!!",
    "c) EU VOU CHAMAR A POLÍCIA AGOURAMMM"
]
]

dialogoB = "A regra do mercado é usar, no máximo, 10 cupons, NÃO É PRA USAR ESSA QUANTIDADE!!"

from .vida import Sistema_Vida, Sistema_Vida_Boss
import random
import pygame

#fundo
backgroundBoss = pygame.image.load("Mulquirana-life/assets/backgrounds/gerente-bravo.jpg")
backgroundBoss = pygame.transform.scale(
    backgroundBoss,
    (800, 600)
)
fonte = pygame.font.Font(None, 25)
#cores
preto = (0, 0, 0)
vermelho = (180, 30, 30)
verde = (0, 100,0)

situação = True #pra saber se o player morreu ou não
vidas = [1,1] #o primeiro é do player, o segundo é do boss
rollP = 0 #rolagem do player
rollB = 0 #rolagem do boss
rolagem = False
rolados = False

def Sistema_Boss_Fight():
    global rollP, rollB, rolagem, rolados #global faz a função pegar variáveis que estão fora dela
    if rolagem == True:
        rollP = random.randint(1, 20) #rolagem do player
        rollB = random.randint(1,20) #rolagem do boss
        while rollP == rollB:
            rollP = random.randint(1, 20) #rolagem do player
            rollB = random.randint(1,20) #rolagem do boss
        rolagem = False
        rolados = True
    if rollP > rollB:
        print(dialogosP[0])
        for i in range(3):
            print(dialogosP[0][i])
        resposta = int(input("Escolha sua resposta digitando 1, 2 ou 3:"))
        fala = resposta - 1
        vidas[1] = Sistema_Vida_Boss(vidas[1])
    else:
        print(dialogoB)
        vidas[0] = Sistema_Vida(vidas[0])
        print(f"Você perdeu! O gerente tirou {rollB}, e você só tirou {rollP}")
    
def desenhar_boss(tela):
    tela.blit(backgroundBoss, (0,0))
    texto = fonte.render(dialogoB, True, preto)
    tela.blit(texto, (30,40))
    if rolados == True:
        tP = fonte.render(f"Jogador: {rollP}", True, preto)
        tB = fonte.render(f"Gerente: {rollB}", True, vermelho)
        tela.blit(tP, (10,500))
        tela.blit(tB, (10,100))
    if vidas[1] == 0:
        vt = fonte.render("PARABÉNS! Você matou o gerente com o seu argumento extraordinário!", True, verde)
        tela.blit(vt,(100,300))
