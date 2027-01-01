# Arquitetura do código

O jogo está em `pong.py`. As constantes ficam no topo e as classes vêm depois. São 14 classes e 3 funções pequenas (`caminho_da_letra`, `confirmou` e `delta_time`).

## Quem guarda quem

```
Jogo                         (janela, laço, troca de tela, músicas, FPS)
├── Menu → Botao × 5 → Elemento × 2 (imagem normal e selecionada)
├── Menu → Botao × 3   (escolha de 1 ou 2 jogadores)
├── Manual → TextoSprite (título e rodapé)
├── Opcoes → TextoSprite (guarda se o FPS aparece)
├── Vitoria → Elemento × 2 (títulos), TextoSprite, Music
└── Partida                  (criada a cada modo escolhido)
      ├── Elemento           (linha central)
      ├── Jogador × 2 → Raquete   (com 1 jogador, o da direita é um Computador)
      ├── Bola
      └── Placar → TextoSprite × 2
```

## Herança: "é um" e "tem um"

```
Scene (PPlay)
└── Menu, Manual, Opcoes, Vitoria, Partida    são telas: têm loop() e draw()

Jogador
└── Computador          é um Jogador que olha a bola em vez do teclado

Sprite (PPlay)
└── Elemento            é um Sprite, e sabe se centralizar
      ├── Raquete       é um Elemento
      └── Bola          é um Elemento
```

O resto é "tem um": o `Jogador` tem uma `Raquete`, a `Partida` tem jogadores, bola e placar, o `Botao` tem duas imagens.

## As classes

| Classe | Responsabilidade |
|---|---|
| `Jogo` | Abre a janela e roda o laço. Troca de tela com `mostra(tela)` e escolhe a música. Guarda a tela atual só para saber o que o `ESC` faz. |
| `Elemento` | Um `Sprite` do PPlay com `centraliza(horizontal, vertical)`. |
| `Raquete` | `Elemento` com `lado` (`ESQUERDA` ou `DIREITA`). Nasce na margem certa e `anda(direcao, dt, velocidade)` sem sair da tela. A velocidade, se não for passada, é `VELOCIDADE_RAQUETE`. |
| `Jogador` | Tem uma `Raquete`, as teclas (cima e baixo) e os pontos. `atualiza(dt)` lê o teclado e move a raquete. |
| `Computador` | Um `Jogador` sem teclas: o `atualiza(dt)` move a raquete olhando a bola que recebeu na criação. |
| `Bola` | `Elemento` que `anda(dt)`, `quica()` no topo e na base, `rebate(raquete)` (define o ângulo pelo ponto da batida e acelera), diz por qual lado `saida()` e `reinicia(lado)` no centro com um ângulo sorteado. |
| `Partida` | As regras: move os jogadores e a bola, vê o rebate, o gol (`gol(lado)`), os pontos e quem venceu: ao chegar a `PONTOS_PARA_VENCER`, chama `ao_vencer`. |
| `Placar` | Mostra os pontos de cada jogador, um de cada lado da linha central, com os dígitos em pixel. Só refaz o número quando os pontos mudam. |
| `TextoSprite` | Escreve um texto com uma imagem por caractere (`sprites/ui/font/` para letras, `sprites/game/digits/` para números). |
| `Botao` | Um botão do menu: imagem normal, imagem selecionada e se está selecionado. |
| `Menu` | O logo e os botões cujos nomes recebeu. Serve ao menu principal e à escolha de modo. ↑ e ↓ trocam a seleção, `escolhida()` diz qual opção o ENTER confirmou. Chama a função que recebeu para aquela opção. |
| `Manual` | A tela "Como jogar". O corpo usa a fonte do sistema (`draw_text`) para ficar legível. |
| `Opcoes` | A tela de opções. Por enquanto tem uma só: mostrar o FPS (sim ou não). O ENTER troca. O `Jogo` lê `opcoes.mostrar_fps` e desenha o FPS em qualquer tela, no canto superior esquerdo. Começa desligado. |
| `Vitoria` | A tela de quem venceu: o título pisca e toca o jingle uma vez. |

## Decisões de funcionamento

- **Telas:** cada tela herda de `Scene`. A cada quadro, `SceneManager.run()` chama o `loop()` e o `draw()` da tela atual. Se o `loop()` trocar de tela, o `draw()` do mesmo quadro já é o da nova.
- **Troca de tela:** a tela não conhece o `Jogo` nem as outras telas; recebe na criação a função que deve chamar (`Menu` recebe os nomes dos botões e um dicionário nome → função, `Partida` recebe o modo e `ao_vencer` e `Vitoria` recebe `ao_confirmar`).
- **ESC:** no menu sai do jogo. Na escolha de modo, no manual, nas opções, na partida (desistir) e na vitória volta ao menu. Usa `key_down`, que só vale no quadro em que a tecla foi apertada.
- **Partida nova:** o `Jogo` cria uma `Partida` ao escolher o modo, e ela deixa de ser usada quando a tela troca. Por isso toda partida começa em 0 a 0.
- **Modo:** "Jogar" abre a escolha de modo, sempre com "1 jogador" selecionado. O modo (`UM_JOGADOR` ou `DOIS_JOGADORES`) vai para a `Partida`. Com 1 jogador, a `Partida` cria um `Computador` na direita; por isso a bola é criada antes dos jogadores. A música da partida só começa depois da escolha.
- **Computador:** persegue a bola só quando ela vem para o lado dele e já passou do meio, a `VELOCIDADE_COMPUTADOR` (350 px/s, contra 400 do jogador). Mira `DESVIO_COMPUTADOR` (10 px) fora do meio da raquete, para a bola na metade de cima sair para cima e a de baixo sair para baixo. No resto do tempo passeia: de tempos em tempos (`TEMPO_PASSEIO`) decide se mexe um pouco ou se fica parado, mais devagar (`VELOCIDADE_PASSEIO`). A menos de `DISTANCIA_DE_FREIO` (40 px) do alvo, anda proporcionalmente mais devagar, o que deixa o movimento suave e sem tremor. O sorteio vale só para o passeio; a reação à bola não é aleatória, e ele erra quando a bola é rápida demais.
- **Lados:** `ESQUERDA = -1` e `DIREITA = 1`. Os jogadores ficam num dicionário por lado, então quem pontua quando a bola sai por `lado` é `jogadores[-lado]`.
- **Direção da bola:** cada saída sorteia um ângulo entre `-ANGULO_MAXIMO` e `+ANGULO_MAXIMO` graus em relação à horizontal. `dir_x = cos` e `dir_y = sen`, então a velocidade total é sempre `velocidade`. Depois de um gol, a bola sai para o lado de quem sofreu o gol, sem esperar nenhuma tecla.
- **Rebate:** a distância entre o centro da bola e o centro da raquete, dividida por metade da altura da raquete e limitada entre -1 e 1, vezes `ANGULO_MAXIMO`, dá o ângulo: no meio a bola sai reta, na ponta sai a 60 graus. O lado horizontal é sempre o oposto ao da raquete (`-raquete.lado`). O limite existe porque a bola pode encostar na ponta com o centro fora da raquete.
- **Delta time:** a bola e as raquetes andam em pixels por segundo. As telas leem o `dt` com a função `delta_time()`, limitado a `DT_MAXIMO` (1/30 s), para o tempo da abertura do PPlay não causar um salto no 2º quadro.
- **Música:** o `Music` do PPlay usa um canal só, então cada música nova substitui a anterior: menu (loop), partida (loop) e o jingle de vitória (uma vez).
- **Teclas:** o `ENTER` também aceita o do teclado numérico (`KP_ENTER`).
