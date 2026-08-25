import pygame, random

class Cano:
    def __init__(self, tela):
        self.imagem = pygame.image.load('assets/cano.png')
        self.tela = tela # tela do jogo
        self.altura_base = random.randint(100,300) # altura do cano
        self.x = tela.get_width()
        self.distancia = 50
        
        self.cano_cima = self.altura_base - self.imagem.get_height()-self.distancia
        # definimos a altura do cano de cima como: 
        # altura base menos a altura da imagem menos a distancia
        # o que faz o cano ficar para cima
        self.cano_baixo = self.altura_base + self.distancia
        
        self.velocidade = 2

    def atualizar(self):
        self.x -= self.velocidade # faz o cano andar à esquerda
        if self.x < -self.imagem.get_width(): # se a imagem sair da tela:
            self.x = self.tela.get_width() # volta à direita
            self.altura_base = random.randint(100,300) # atualiza a altura do cano
            #atualiza a pos. dos canos
            self.cano_cima = self.altura_base - self.imagem.get_height()-self.distancia
            self.cano_baixo = self.altura_base + self.distancia
    
    def desenhar(self):
        imagem_invertida = pygame.transform.flip(self.imagem, False, True) # inverte o cano para ele ficar na vertical
       
        self.tela.blit(imagem_invertida,(self.x, self.cano_cima)) # cano de cima
        self.tela.blit(self.imagem,(self.x, self.cano_baixo))

    def detectarColisao(self, rectJogador):
        # colisão dos canos
        rectCanoCima = pygame.Rect((self.x, self.cano_cima), self.imagem.get_size())
        rectCanoBaixo = pygame.Rect((self.x, self.cano_baixo), self.imagem.get_size())
        
        # Muito legal essas funções de colisão do PyGame!!!
        if rectJogador.colliderect(rectCanoCima) or rectJogador.colliderect(rectCanoBaixo):
            return True
        else:
            return False