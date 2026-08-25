import pygame

class Jogador:
    def __init__(self, tela, x, y):
        self.posicao = [x, y] # posição inicial do pássaro é passado pelos parâmetros do método construtor
        self.tamanho = [32, 32] # tamanho do player
        self.rect = pygame.Rect(self.posicao, self.tamanho) # usaremos para detectar a colisão do player

        self.contador = 0 # conta as atualizações necessárias antes de mudar os sprites do player
        self.imagemAtual = 0
        self.tela = tela # tela do jogo do main.py
        self.listaImagens = [] # cria uma lista vazia que receberá as imagens do player

        for i in range(3): # pois temos 3 imagens do player
            imagem = pygame.image.load(f'assets/passaro-{i}.png') # jeito chique de alterar as imagens, amei!
            imagem = pygame.transform.scale(imagem, self.tamanho) # escala a imagem para as proporções corretas

            self.listaImagens.append(imagem) # inserimos as imagens na lista

        self.velocidadeAtual = 0
        self.gravidade = 1/60*10 # divide por 60 para calcular em segundos
        self.velocidadeMaxima = 1/60*100
    
    def desenhar(self):
        self.contador += 1
        if self.contador > 5: 
            self.contador = 0
            self.imagemAtual = (self.imagemAtual + 1) % 3 # adiciona 1 a imagem atual e pega o resto da divisão por 3, sendo apenas as imagens 0, 1 e 2
        self.tela.blit(self.listaImagens[self.imagemAtual], self.posicao) # desenha, por fim, a imagem

    def atualizar(self):
        self.velocidadeAtual = min(self.velocidadeAtual + self.gravidade, self.velocidadeMaxima)
        self.posicao = [self.posicao[0], self.posicao[1]+ self.velocidadeAtual]
        # pos. x e pos. y + velocidade do player
        self.rect = pygame.Rect(self.posicao, self.tamanho) # faz a colisao acompanhar o player

        self.teclas = pygame.key.get_pressed()
        if self.teclas[pygame.K_SPACE]:
            self.velocidadeAtual = -self.velocidadeMaxima * 2 
            # é negativo porque o plano cartesiano do pygame é invertido

    def getRect(self):
        return pygame.Rect(self.posicao, self.tamanho) # retorna onde esta a colisao do player
