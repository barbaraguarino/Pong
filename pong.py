import math
import random
from PPlay.window import Window
from PPlay.sprite import Sprite
from PPlay.sound import Music
from PPlay.fontes import Fontes
from PPlay.scenemanager import Scene, SceneManager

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
UM_JOGADOR = '1_jogador'
DOIS_JOGADORES = '2_jogadores'
VOLTAR = 'voltar'
MODO_OPCOES = (UM_JOGADOR, DOIS_JOGADORES, VOLTAR)
BOTAO_PNG = 'sprites/ui/buttons/btn_{}.png'
BOTAO_SELECIONADO_PNG = 'sprites/ui/buttons/btn_{}_selected.png'
BOTOES_Y = 300
BOTOES_ESPACO = 64

PONTOS_PARA_VENCER = 11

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
VELOCIDADE_COMPUTADOR = 350
DISTANCIA_DE_FREIO = 40
DESVIO_COMPUTADOR = 10
VELOCIDADE_PASSEIO = 120
TEMPO_PASSEIO = (0.4, 1.2)
CHANCE_DE_PASSEAR = 0.6
DISTANCIA_PASSEIO = 150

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


def delta_time():
    return min(Window.get_instance().delta_time(), DT_MAXIMO)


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

    def anda(self, direcao, dt, velocidade=VELOCIDADE_RAQUETE):
        altura = Window.get_instance().altura
        self.y += velocidade * direcao * dt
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
            # Onde bateu: -1 na ponta de cima, 0 no meio, 1 na ponta de baixo.
            distancia = (self.y + self.height / 2) - (raquete.y + raquete.height / 2)
            posicao = max(-1, min(distancia / (raquete.height / 2), 1))
            angulo = math.radians(posicao * ANGULO_MAXIMO)
            self.dir_x = -raquete.lado * math.cos(angulo)
            self.dir_y = math.sin(angulo)
            self.velocidade = min(self.velocidade + AUMENTO_POR_BATIDA, VELOCIDADE_MAXIMA)

    def saida(self):
        largura = Window.get_instance().largura
        if self.x <= 0:
            return ESQUERDA
        if self.x + self.width >= largura:
            return DIREITA
        return None


class Computador(Jogador):
    def __init__(self, caminho, lado, bola):
        super().__init__(caminho, lado, teclas=())
        self.bola = bola
        self.velocidade = VELOCIDADE_COMPUTADOR
        self.alvo_passeio = self.centro()
        self.espera = 0

    def centro(self):
        return self.raquete.y + self.raquete.height / 2

    def passeia(self, dt):
        # De tempos em tempos, decide se mexe um pouco ou se fica parado.
        self.espera -= dt
        if self.espera <= 0:
            self.espera = random.uniform(*TEMPO_PASSEIO)
            self.alvo_passeio = self.centro()
            if random.random() < CHANCE_DE_PASSEAR:
                self.alvo_passeio += random.uniform(-DISTANCIA_PASSEIO, DISTANCIA_PASSEIO)

    def atualiza(self, dt):
        metade = Window.get_instance().largura / 2
        vindo = self.bola.dir_x * self.raquete.lado > 0
        # Só persegue quando a bola vem e já passou do meio; senão, passeia.
        if vindo and self.bola.x > metade:
            centro_bola = self.bola.y + self.bola.height / 2
            # Bate fora do meio da raquete, para não devolver sempre reto:
            # bola na metade de cima sai para cima; na de baixo, para baixo.
            if centro_bola < Window.get_instance().altura / 2:
                alvo = centro_bola + DESVIO_COMPUTADOR
            else:
                alvo = centro_bola - DESVIO_COMPUTADOR
            velocidade = self.velocidade
            self.alvo_passeio = self.centro()
        else:
            self.passeia(dt)
            alvo = self.alvo_passeio
            velocidade = VELOCIDADE_PASSEIO
        # Perto do alvo, vai mais devagar: o movimento fica suave e não treme.
        direcao = max(-1, min((alvo - self.centro()) / DISTANCIA_DE_FREIO, 1))
        self.raquete.anda(direcao, dt, velocidade)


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


class Partida(Scene):
    def __init__(self, modo, ao_vencer):
        super().__init__()
        self.ao_vencer = ao_vencer
        self.linha = Elemento(LINHA_CENTRAL_PNG)
        self.linha.centraliza()
        self.bola = Bola(BOLA_PNG)
        if modo == DOIS_JOGADORES:
            direita = Jogador(RAQUETE_P2_PNG, DIREITA, TECLAS_P2)
        else:
            direita = Computador(RAQUETE_P2_PNG, DIREITA, self.bola)
        self.jogadores = {
            ESQUERDA: Jogador(RAQUETE_P1_PNG, ESQUERDA, TECLAS_P1),
            DIREITA: direita,
        }
        self.placar = Placar(self.jogadores)

    def loop(self):
        dt = delta_time()
        for jogador in self.jogadores.values():
            jogador.atualiza(dt)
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
        self.bola.reinicia(lado)
        if jogador.pontos >= PONTOS_PARA_VENCER:
            self.ao_vencer(-lado)

    def draw(self):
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


class Menu(Scene):
    def __init__(self, nomes, acoes):
        super().__init__()
        self.acoes = acoes
        self.logo = Elemento(LOGO_PNG)
        self.logo.centraliza(vertical=False)
        self.logo.y = LOGO_Y

        self.botoes = [Botao(opcao) for opcao in nomes]
        for i, botao in enumerate(self.botoes):
            botao.set_position(self.janela.largura / 2 - botao.normal.width / 2,
                               BOTOES_Y + i * BOTOES_ESPACO)
        self.indice = 0
        self.botoes[self.indice].selecionado = True

    def loop(self):
        if self.teclado.key_down(TECLA_CIMA):
            self.seleciona(self.indice - 1)
        if self.teclado.key_down(TECLA_BAIXO):
            self.seleciona(self.indice + 1)
        acao = self.acoes.get(self.escolhida())
        if acao is not None:
            acao()

    def seleciona(self, indice):
        self.botoes[self.indice].selecionado = False
        self.indice = indice % len(self.botoes)
        self.botoes[self.indice].selecionado = True

    def escolhida(self):
        if confirmou():
            return self.botoes[self.indice].opcao
        return None

    def draw(self):
        self.logo.draw()
        for botao in self.botoes:
            botao.desenha()


class Manual(Scene):
    def __init__(self):
        super().__init__()
        self.titulo = TextoSprite(MANUAL_TITULO)
        self.titulo.centraliza(MANUAL_TITULO_Y)

        fonte = Fontes.obter(None, MANUAL_TEXTO_TAMANHO)
        self.linhas = []
        for i, linha in enumerate(MANUAL_LINHAS):
            x = self.janela.largura / 2 - fonte.size(linha)[0] / 2
            self.linhas.append((linha, x, MANUAL_TEXTO_Y + i * MANUAL_ESPACO))

        self.rodape = TextoSprite(MANUAL_RODAPE)
        self.rodape.centraliza(MANUAL_RODAPE_Y)

    def draw(self):
        self.titulo.desenha()
        for linha, x, y in self.linhas:
            self.janela.draw_text(linha, x, y, MANUAL_TEXTO_TAMANHO)
        self.rodape.desenha()


class Opcoes(Scene):
    def __init__(self):
        super().__init__()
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

    def loop(self):
        if confirmou():
            self.mostrar_fps = not self.mostrar_fps

    def draw(self):
        self.titulo.desenha()
        self.textos_fps[self.mostrar_fps].desenha()
        self.instrucao.desenha()
        self.rodape.desenha()


class Vitoria(Scene):
    def __init__(self, ao_confirmar):
        super().__init__()
        self.ao_confirmar = ao_confirmar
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

    def loop(self):
        self.tempo = (self.tempo + delta_time()) % (2 * VITORIA_PISCA)
        if confirmou():
            self.ao_confirmar()

    def draw(self):
        if self.tempo < VITORIA_PISCA:
            self.titulos[self.vencedor].draw()
        self.instrucao.desenha()


class Jogo:
    def __init__(self):
        self.janela = Window(LARGURA, ALTURA, TITULO)
        self.menu = Menu(MENU_OPCOES, {
            JOGAR: self.abre_escolha_modo,
            COMO_JOGAR: self.abre_manual,
            OPCOES: self.abre_opcoes,
            SAIR: self.sair,
        })
        self.escolha_modo = Menu(MODO_OPCOES, {
            UM_JOGADOR: lambda: self.jogar(UM_JOGADOR),
            DOIS_JOGADORES: lambda: self.jogar(DOIS_JOGADORES),
            VOLTAR: self.volta_ao_menu,
        })
        self.manual = Manual()
        self.opcoes = Opcoes()
        self.vitoria = Vitoria(self.volta_ao_menu)
        self.musica_menu = Music(MENU_MUSICA)
        self.musica_partida = Music(PARTIDA_MUSICA)
        self.rodando = True
        self.mostra(self.menu)
        self.toca(self.musica_menu)

    def run(self):
        while self.rodando:
            if self.janela.keyboard.key_down(TECLA_SAIR):
                self.voltar()
            SceneManager.run()
            if self.opcoes.mostrar_fps:
                self.desenha_fps()
            self.janela.update()
        self.janela.close()

    def desenha_fps(self):
        fps = int(self.janela.get_fps())
        self.janela.draw_text(f"FPS: {fps}", FPS_X, FPS_Y, FPS_TAMANHO, FPS_COR)

    def toca(self, musica):
        musica.play(loops=-1, fade_in_ms=MUSICA_FADE_MS)

    def mostra(self, tela):
        self.tela = tela
        SceneManager.change_scene(tela)

    def abre_escolha_modo(self):
        self.escolha_modo.seleciona(0)
        self.mostra(self.escolha_modo)

    def jogar(self, modo):
        self.toca(self.musica_partida)
        self.mostra(Partida(modo, self.vence))

    def abre_manual(self):
        self.mostra(self.manual)

    def abre_opcoes(self):
        self.mostra(self.opcoes)

    def vence(self, vencedor):
        self.vitoria.inicia(vencedor)
        self.mostra(self.vitoria)

    def sair(self):
        self.rodando = False

    def volta_ao_menu(self):
        if self.tela is self.vitoria:
            self.vitoria.para()
        if self.tela not in (self.escolha_modo, self.manual, self.opcoes):
            self.toca(self.musica_menu)
        self.mostra(self.menu)

    def voltar(self):
        if self.tela is self.menu:
            self.sair()
        else:
            self.volta_ao_menu()


Jogo().run()
