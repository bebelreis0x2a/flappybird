import pygame
from scripts.cano import Cano
from scripts.jogador import Jogador
from scripts.interfaces import Texto, Botao

class Partida:
    def __init__(self, tela):
        self.tela = tela
        self.jogador = Jogador(tela, 100, 100)
        self.cano = Cano(tela)
        self.estado = "partida" #indica o estado atual do jogo, se perdemos ou não

        self.pontosValor = 0
        self.contador = 0
        self.pontosTexto = Texto(tela, str(self.pontosValor),10,10,(255,255,255),30)

    def atualizar(self):
        self.estado = "partida"
        self.jogador.atualizar()
        self.cano.atualizar()

        self.contador += 1
        if self.contador > 60:
            self.pontosValor += 1
            self.contador = 0
            self.pontosTexto.atualizarTexto(str(self.pontosValor))
        # aqui, desenhamos os pontos
        self.pontosTexto.desenhar()

        if self.cano.detectarColisao(self.jogador.getRect()):
            self.estado = "menu"
            self.jogador.posicao = (100, 100)
            self.cano.x = self.tela.get_width()
            # zerando os pontos
            self.pontosValor = 0

        self.jogador.desenhar()
        self.cano.desenhar()

        return self.estado
    
class Menu:
    def __init__(self, tela):
        self.tela = tela
        self.titulo = Texto(tela, 'My Awesome Flappy Bird ><!', 10, 20, (255,255,255), 50)
        self.estado = "menu"
        self.botao_jogar = Botao(tela, "Jogar!", 10, 100, 50, (0, 150, 0), (255, 255, 255))

    def atualizar(self):
        self.estado = "menu"
        self.titulo.desenhar()
        self.botao_jogar.desenhar()

        if self.botao_jogar.get_click():
            self.estado = "partida"

        return self.estado

