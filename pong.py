import math
import random
from PPlay.window import Window
from PPlay.sprite import Sprite
from PPlay.sound import Music
from PPlay.fontes import Fontes

LARGURA = 1200
ALTURA = 800
TITULO = "Pong"

ESQUERDA = -1
DIREITA = 1

TECLA_SAIR = 'ESC'
TECLAS_CONFIRMAR = ('ENTER', 'KP_ENTER')
TECLA_CIMA = 'UP'
TECLA_BAIXO = 'DOWN'

LOGO_PNG = 'sprites/ui/logo/logo_pong.png'
LOGO_Y = 150

JOGAR = 'jogar'
COMO_JOGAR = 'como_jogar'
RANKING = 'ranking'
OPCOES = 'opcoes'
SAIR = 'sair'
MENU_OPCOES = (JOGAR, COMO_JOGAR, RANKING, OPCOES, SAIR)
BOTAO_PNG = 'sprites/ui/buttons/btn_{}.png'
BOTAO_SELECIONADO_PNG = 'sprites/ui/buttons/btn_{}_selected.png'
BOTOES_Y = 300
BOTOES_ESPACO = 64

PONTOS_PARA_VENCER = 11

TELA_MENU = 'menu'
TELA_MANUAL = 'manual'
TELA_OPCOES = 'opcoes'
TELA_JOGO = 'jogo'
TELA_VITORIA = 'vitoria'

VENCEDOR_PNG = {
    ESQUERDA: 'sprites/ui/headings/text_jogador1_venceu.png',
    DIREITA: 'sprites/ui/headings/text_jogador2_venceu.png',
}
VITORIA_Y = 300
VITORIA_PISCA = 0.5
VITORIA_MUSICA = 'sounds/music/jingle_vitoria.wav'
MENU_MUSICA = 'sounds/music/music_menu.wav'
PARTIDA_MUSICA = 'sounds/music/music_partida.wav'
MUSICA_FADE_MS = 500
VITORIA_INSTRUCAO = 'APERTE ENTER PARA VOLTAR'
VITORIA_INSTRUCAO_Y = 500

FONTE_PASTA = 'sprites/ui/font'
FONTE_SIMBOLOS = {':': 'colon', ',': 'comma', '-': 'dash', '!': 'exclaim',
                  '.': 'period', '+': 'plus', '?': 'question'}
FONTE_ESPACAMENTO = 4
DIGITOS_PASTA = 'sprites/game/digits'

FPS_X = 10
FPS_Y = 10
FPS_TAMANHO = 20
FPS_COR = (255, 255, 0)

OPCOES_TITULO = 'OPCOES'
OPCOES_TITULO_Y = 150
OPCOES_FPS = {True: 'MOSTRAR FPS: SIM', False: 'MOSTRAR FPS: NAO'}
OPCOES_FPS_Y = 350
OPCOES_INSTRUCAO = 'APERTE ENTER PARA TROCAR'
OPCOES_INSTRUCAO_Y = 500

MANUAL_TITULO = 'COMO JOGAR'
MANUAL_TITULO_Y = 80
MANUAL_TEXTO_Y = 200
MANUAL_ESPACO = 60
MANUAL_TEXTO_TAMANHO = 30
MANUAL_LINHAS = (
    'Jogador 1 (esquerda): W sobe e S desce.',
    'Jogador 2 (direita): seta para cima sobe e seta para baixo desce.',
    'Rebata a bola com a raquete: a cada batida ela fica mais rápida.',
    'Se a bola passar pela sua raquete, o adversário ganha 1 ponto.',
    f'Quem fizer {PONTOS_PARA_VENCER} pontos primeiro vence.',
    'No menu, use as setas e o ENTER.',
    'Durante a partida, aperte ESC para desistir e voltar ao menu.',
)
MANUAL_RODAPE = 'APERTE ESC PARA VOLTAR'
MANUAL_RODAPE_Y = 680

PLACAR_Y = 30
PLACAR_DISTANCIA_CENTRO = 120

LINHA_CENTRAL_PNG = 'sprites/game/court/center_line.png'
RAQUETE_P1_PNG = 'sprites/game/paddles/paddle_p1.png'
RAQUETE_P2_PNG = 'sprites/game/paddles/paddle_p2.png'

BOLA_PNG = 'sprites/game/ball/ball.png'
VELOCIDADE_INICIAL = 150
AUMENTO_POR_BATIDA = 20
VELOCIDADE_MAXIMA = 400
ANGULO_MAXIMO = 60

MARGEM_RAQUETE = 40
VELOCIDADE_RAQUETE = 400

TECLAS_P1 = ('w', 's')
TECLAS_P2 = ('up', 'down')

DT_MAXIMO = 1/30


def caminho_da_letra(letra):
    if letra.isdigit():
        return f'{DIGITOS_PASTA}/digit_{letra}.png'
    nome = FONTE_SIMBOLOS.get(letra, letra)
    return f'{FONTE_PASTA}/char_{nome}.png'


def confirmou():
    teclado = Window.get_instance().keyboard
    return any(teclado.key_down(tecla) for tecla in TECLAS_CONFIRMAR)


class Elemento(Sprite):
    def centraliza(self, horizontal=True, vertical=True):
        janela = Window.get_instance()
        if horizontal:
            self.x = janela.largura / 2 - self.width / 2
        if vertical:
            self.y = janela.altura / 2 - self.height / 2


class TextoSprite:
    def __init__(self, texto):
        texto = texto.upper()
        self.letras = {}
        for i, letra in enumerate(texto):
            if letra != ' ':
                self.letras[i] = Elemento(caminho_da_letra(letra))

        primeira = next(iter(self.letras.values()))
        self.passo = primeira.width + FONTE_ESPACAMENTO
        self.largura = len(texto) * self.passo - FONTE_ESPACAMENTO

    def set_position(self, x, y):
        for i, letra in self.letras.items():
            letra.set_position(x + i * self.passo, y)

    def centraliza(self, y):
        largura_da_tela = Window.get_instance().largura
        self.set_position(largura_da_tela / 2 - self.largura / 2, y)

    def desenha(self):
        for letra in self.letras.values():
            letra.draw()


class Raquete(Elemento):
    def __init__(self, caminho, lado):
        super().__init__(caminho)
        self.lado = lado
        self.centraliza(horizontal=False)
        if lado == ESQUERDA:
            self.x = MARGEM_RAQUETE
        else:
            self.x = Window.get_instance().largura - MARGEM_RAQUETE - self.width

    def anda(self, direcao, dt):
        altura = Window.get_instance().altura
        self.y += VELOCIDADE_RAQUETE * direcao * dt
        self.y = max(0, min(self.y, altura - self.height))


class Jogador:
    def __init__(self, caminho, lado, teclas):
        self.raquete = Raquete(caminho, lado)
        self.teclas = teclas
        self.pontos = 0

    def marca_ponto(self):
        self.pontos += 1

    def atualiza(self, dt):
        teclado = Window.get_instance().keyboard
        cima, baixo = self.teclas
        if teclado.key_pressed(cima):
            self.raquete.anda(-1, dt)
        if teclado.key_pressed(baixo):
            self.raquete.anda(1, dt)

    def desenha(self):
        self.raquete.draw()


class Bola(Elemento):
    def __init__(self, caminho):
        super().__init__(caminho)
        self.reinicia(random.choice([ESQUERDA, DIREITA]))

    def reinicia(self, dir_x):
        self.centraliza()
        self.velocidade = VELOCIDADE_INICIAL
        angulo = math.radians(random.uniform(-ANGULO_MAXIMO, ANGULO_MAXIMO))
        self.dir_x = dir_x * math.cos(angulo)
        self.dir_y = math.sin(angulo)

    def anda(self, dt):
        self.x += self.velocidade * self.dir_x * dt
        self.y += self.velocidade * self.dir_y * dt

    def quica(self):
        altura = Window.get_instance().altura
        if self.y <= 0:
            self.dir_y = abs(self.dir_y)
        if self.y + self.height >= altura:
            self.dir_y = -abs(self.dir_y)

    def rebate(self, raquete):
        indo_para_a_raquete = self.dir_x * raquete.lado > 0
        if indo_para_a_raquete and self.collided(raquete):
            self.dir_x = -self.dir_x
            self.velocidade = min(self.velocidade + AUMENTO_POR_BATIDA, VELOCIDADE_MAXIMA)

    def saida(self):
        largura = Window.get_instance().largura
        if self.x <= 0:
            return ESQUERDA
        if self.x + self.width >= largura:
            return DIREITA
        return None


class Placar:
    def __init__(self, jogadores):
        self.jogadores = jogadores
        self.numeros = {}
        self.mostrados = {}
        for lado, jogador in jogadores.items():
            self.mostra(lado, jogador.pontos)

    def mostra(self, lado, pontos):
        numero = TextoSprite(str(pontos))
        centro = Window.get_instance().largura / 2 + lado * PLACAR_DISTANCIA_CENTRO
        numero.set_position(centro - numero.largura / 2, PLACAR_Y)
        self.numeros[lado] = numero
        self.mostrados[lado] = pontos

    def desenha(self):
        for lado, jogador in self.jogadores.items():
            if jogador.pontos != self.mostrados[lado]:
                self.mostra(lado, jogador.pontos)
            self.numeros[lado].desenha()


class Partida:
    def __init__(self):
        self.linha = Elemento(LINHA_CENTRAL_PNG)
        self.linha.centraliza()
        self.jogadores = {
            ESQUERDA: Jogador(RAQUETE_P1_PNG, ESQUERDA, TECLAS_P1),
            DIREITA: Jogador(RAQUETE_P2_PNG, DIREITA, TECLAS_P2),
        }
        self.vencedor = None
        self.bola = Bola(BOLA_PNG)
        self.placar = Placar(self.jogadores)

    def atualiza(self, dt):
        for jogador in self.jogadores.values():
            jogador.atualiza(dt)
        if self.vencedor is not None:
            return
        self.bola.anda(dt)
        self.bola.quica()
        for jogador in self.jogadores.values():
            self.bola.rebate(jogador.raquete)
        lado = self.bola.saida()
        if lado is not None:
            self.gol(lado)

    def gol(self, lado):
        jogador = self.jogadores[-lado]
        jogador.marca_ponto()
        if jogador.pontos >= PONTOS_PARA_VENCER:
            self.vencedor = -lado
        self.bola.reinicia(lado)

    def desenha(self):
        self.linha.draw()
        self.placar.desenha()
        for jogador in self.jogadores.values():
            jogador.desenha()
        self.bola.draw()


class Botao:
    def __init__(self, opcao):
        self.opcao = opcao
        self.normal = Elemento(BOTAO_PNG.format(opcao))
        self.destacado = Elemento(BOTAO_SELECIONADO_PNG.format(opcao))
        self.selecionado = False

    def set_position(self, x, y):
        self.normal.set_position(x, y)
        self.destacado.set_position(x, y)

    def desenha(self):
        if self.selecionado:
            self.destacado.draw()
        else:
            self.normal.draw()


class Menu:
    def __init__(self):
        self.janela = Window.get_instance()
        self.logo = Elemento(LOGO_PNG)
        self.logo.centraliza(vertical=False)
        self.logo.y = LOGO_Y

        self.botoes = [Botao(opcao) for opcao in MENU_OPCOES]
        for i, botao in enumerate(self.botoes):
            botao.set_position(self.janela.largura / 2 - botao.normal.width / 2,
                               BOTOES_Y + i * BOTOES_ESPACO)
        self.indice = 0
        self.botoes[self.indice].selecionado = True

    def atualiza(self):
        teclado = self.janela.keyboard
        if teclado.key_down(TECLA_CIMA):
            self.seleciona(self.indice - 1)
        if teclado.key_down(TECLA_BAIXO):
            self.seleciona(self.indice + 1)

    def seleciona(self, indice):
        self.botoes[self.indice].selecionado = False
        self.indice = indice % len(self.botoes)
        self.botoes[self.indice].selecionado = True

    def escolhida(self):
        if confirmou():
            return self.botoes[self.indice].opcao
        return None

    def desenha(self):
        self.logo.draw()
        for botao in self.botoes:
            botao.desenha()


class Manual:
    def __init__(self):
        self.janela = Window.get_instance()
        self.titulo = TextoSprite(MANUAL_TITULO)
        self.titulo.centraliza(MANUAL_TITULO_Y)

        fonte = Fontes.obter(None, MANUAL_TEXTO_TAMANHO)
        self.linhas = []
        for i, linha in enumerate(MANUAL_LINHAS):
            x = self.janela.largura / 2 - fonte.size(linha)[0] / 2
            self.linhas.append((linha, x, MANUAL_TEXTO_Y + i * MANUAL_ESPACO))

        self.rodape = TextoSprite(MANUAL_RODAPE)
        self.rodape.centraliza(MANUAL_RODAPE_Y)

    def desenha(self):
        self.titulo.desenha()
        for linha, x, y in self.linhas:
            self.janela.draw_text(linha, x, y, MANUAL_TEXTO_TAMANHO)
        self.rodape.desenha()


class Opcoes:
    def __init__(self):
        self.mostrar_fps = False
        self.titulo = TextoSprite(OPCOES_TITULO)
        self.titulo.centraliza(OPCOES_TITULO_Y)
        self.textos_fps = {}
        for ligado, texto in OPCOES_FPS.items():
            self.textos_fps[ligado] = TextoSprite(texto)
            self.textos_fps[ligado].centraliza(OPCOES_FPS_Y)
        self.instrucao = TextoSprite(OPCOES_INSTRUCAO)
        self.instrucao.centraliza(OPCOES_INSTRUCAO_Y)
        self.rodape = TextoSprite(MANUAL_RODAPE)
        self.rodape.centraliza(MANUAL_RODAPE_Y)

    def atualiza(self):
        if confirmou():
            self.mostrar_fps = not self.mostrar_fps

    def desenha(self):
        self.titulo.desenha()
        self.textos_fps[self.mostrar_fps].desenha()
        self.instrucao.desenha()
        self.rodape.desenha()


class Vitoria:
    def __init__(self):
        self.titulos = {}
        for lado, caminho in VENCEDOR_PNG.items():
            titulo = Elemento(caminho)
            titulo.centraliza(vertical=False)
            titulo.y = VITORIA_Y
            self.titulos[lado] = titulo
        self.instrucao = TextoSprite(VITORIA_INSTRUCAO)
        self.instrucao.centraliza(VITORIA_INSTRUCAO_Y)
        self.musica = Music(VITORIA_MUSICA)
        self.vencedor = None
        self.tempo = 0

    def inicia(self, vencedor):
        self.vencedor = vencedor
        self.tempo = 0
        self.musica.play(loops=0, fade_in_ms=0)

    def para(self):
        self.musica.stop(fade_out_ms=100)

    def atualiza(self, dt):
        self.tempo = (self.tempo + dt) % (2 * VITORIA_PISCA)

    def desenha(self):
        if self.tempo < VITORIA_PISCA:
            self.titulos[self.vencedor].draw()
        self.instrucao.desenha()


class Jogo:
    def __init__(self):
        self.janela = Window(LARGURA, ALTURA, TITULO)
        self.menu = Menu()
        self.manual = Manual()
        self.opcoes = Opcoes()
        self.vitoria = Vitoria()
        self.musica_menu = Music(MENU_MUSICA)
        self.musica_partida = Music(PARTIDA_MUSICA)
        self.partida = None
        self.tela = TELA_MENU
        self.rodando = True
        self.toca(self.musica_menu)

    def run(self):
        while self.rodando:
            if self.janela.keyboard.key_down(TECLA_SAIR):
                self.voltar()
            self.atualiza_e_desenha()
            if self.opcoes.mostrar_fps:
                self.desenha_fps()
            self.janela.update()
        self.janela.close()

    def delta_time(self):
        return min(self.janela.delta_time(), DT_MAXIMO)

    def desenha_fps(self):
        fps = int(self.janela.get_fps())
        self.janela.draw_text(f"FPS: {fps}", FPS_X, FPS_Y, FPS_TAMANHO, FPS_COR)

    def toca(self, musica):
        musica.play(loops=-1, fade_in_ms=MUSICA_FADE_MS)

    def volta_ao_menu(self):
        if self.tela == TELA_VITORIA:
            self.vitoria.para()
        if self.tela in (TELA_VITORIA, TELA_JOGO):
            self.partida = None
            self.toca(self.musica_menu)
        self.tela = TELA_MENU

    def voltar(self):
        if self.tela == TELA_MENU:
            self.rodando = False
        else:
            self.volta_ao_menu()

    def atualiza_e_desenha(self):
        if self.tela == TELA_MENU:
            self.atualiza_menu()
            self.menu.desenha()
        elif self.tela == TELA_MANUAL:
            self.manual.desenha()
        elif self.tela == TELA_OPCOES:
            self.opcoes.atualiza()
            self.opcoes.desenha()
        elif self.tela == TELA_VITORIA:
            self.vitoria.atualiza(self.delta_time())
            self.vitoria.desenha()
            if confirmou():
                self.volta_ao_menu()
        else:
            self.partida.atualiza(self.delta_time())
            self.partida.desenha()
            if self.partida.vencedor is not None:
                self.tela = TELA_VITORIA
                self.vitoria.inicia(self.partida.vencedor)

    def atualiza_menu(self):
        self.menu.atualiza()
        opcao = self.menu.escolhida()
        if opcao == JOGAR:
            self.toca(self.musica_partida)
            self.partida = Partida()
            self.tela = TELA_JOGO
        elif opcao == COMO_JOGAR:
            self.tela = TELA_MANUAL
        elif opcao == OPCOES:
            self.tela = TELA_OPCOES
        elif opcao == SAIR:
            self.rodando = False


Jogo().run()
