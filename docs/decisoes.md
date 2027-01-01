# Decisões

Só entram escolhas que mudam o projeto e tinham alternativa real, em poucas linhas. Se uma decisão mudar, atualize o texto dela e diga o que valia antes; o histórico completo fica no Git. Os detalhes de como o código funciona ficam em [`arquitetura.md`](arquitetura.md).

## PPlay antes de código próprio (2026-12-12)

- **Por quê:** é a biblioteca usada na disciplina, e aproveitar o que ela já tem evita criar classes repetidas.
- **Alternativa:** usar o Pygame direto ou criar classes próprias, só quando o PPlay não servir.
- **Atenção:** as telas antigas (`Tela` e `GerenciadorDeTelas`) foram criadas antes desta decisão e saíram na issue 42. No lugar delas, o jogo usa `Scene` e `SceneManager` do PPlay desde a issue 47.

## Classes refeitas do zero, 13 em vez de 15 (2026-12-30, issue 42)

- **Por quê:** a Barbara sentia classes demais e soltas. O caminho da tecla W passava por 6 classes, 4 delas só repassando a chamada.
- **O que mudou:** `Bola` e `Raquete` herdam de `Elemento`, que herda de `Sprite` do PPlay e sabe se centralizar. `Jogador` tem a `Raquete`; saíram `Controle`, `Tela`, `GerenciadorDeTelas`, `Quadra`, `Aviso` e `AvisoVencedor`. O `Jogo` guarda a tela atual e o caminho do W ficou em 3 saltos: `Jogo` → `Partida` → `Jogador` → `Raquete`.
- **Alternativa:** a proposta original da issue (15 para 11 classes, com `Scene` e `SceneManager`). **Não foi testada nesta rodada:** a divisão foi construída funcionalidade por funcionalidade com a Barbara. A migração para `Scene` veio depois, na issue 47.
- **Atenção:** a contagem caiu pouco (15 para 13), mas as classes têm um papel claro e há menos repasse.

## Telas com `Scene`, trocadas por funções (2027-01-01, issue 47)

- **Por quê:** o `Jogo` escolhia a tela com uma string e vários `if/elif`, e ainda faltam pausa, derrota, nome e ranking. Agora as telas herdam de `Scene` e cada uma recebe a função que troca de tela, então não conhece o `Jogo` nem as outras telas. Antes, a string ficava no `Jogo`.
- **Alternativa:** a tela receber o `Jogo`, marcar um atributo para o `Jogo` ler, ou chamar `SceneManager.change_scene` ela mesma.
- **Atenção:** o `loop()` não recebe `dt`; as telas usam a função `delta_time()`.

## A escolha de modo reaproveita o `Menu` (2027-01-01, issue 11)

- **Por quê:** a tela de modo é só o logo e uma lista de botões, como o menu. O `Menu` passou a receber os nomes dos botões.
- **Alternativa:** criar uma classe `EscolhaDeModo`, que repetiria o código do `Menu`.

## Computador é um `Jogador` que reage tarde e passeia (2027-01-01, issue 14)

- **Por quê:** ele tem raquete e pontos como qualquer jogador, e só o `atualiza(dt)` muda. Seguir a bola o tempo todo parecia adivinhação quando a Barbara jogou; agora ele só persegue quando a bola vem e passa do meio.
- **Passeio:** fora da perseguição, às vezes mexe e às vezes fica parado, por sorteio, para parecer humano. Antes voltava ao centro. A issue pede um computador não aleatório: o sorteio não entra na reação à bola.
- **Velocidade:** 350 px/s desde a issue 51. Antes era 300, escolhida quando a raquete só invertia o lado da bola: em simulação contra um adversário que não erra (150 pontos), perdeu o ponto em até 10 rebatidas em 60% das vezes com 250, 50% com 275, 33% com 300 e 31% com 325. Outra sequência de sorteios deu 39% com 300.
- **Alternativa:** uma classe `IA` separada ou uma `Raquete` controlada por estratégia (citadas na issue).

## O lugar da batida define o ângulo (2027-01-01, issue 51)

- **Por quê:** o ângulo só era sorteado na saída, e o sorteio decidia se o computador podia ser vencido. Agora o centro da raquete devolve reto e a ponta devolve a até `ANGULO_MAXIMO` (60 graus, o mesmo limite da saída: metade da velocidade continua na horizontal). Antes a raquete só invertia o lado.
- **Computador:** como mirava o meio da bola, devolvia reto uma bola reta, sem fim. Agora mira 10 px fora do meio; com 20 ou 30 px, errava muito mais na simulação. A velocidade subiu para 350, acima dos 346 px/s que a bola chega a ter na vertical.
- **Medição:** 144 pontos, adversário simulado que não erra, até 40 rebatidas por ponto. Batendo em lugares variados, o computador perdeu 127 pontos (33 em até 10 rebatidas); só nas pontas, 144 (124 em até 10); só no meio, 11.
- **Alternativa:** um ângulo mínimo no rebate, o que impediria a bola de sair reta.

## FPS opcional, desligado por padrão (2026-12-30)

- **Por quê:** o contador de FPS do código antigo é uma ajuda de desenvolvimento, e a Barbara quis que o jogador escolhesse mostrar ou não. Fica em Opções.
- **Alternativa:** deixar sempre ligado, como era antes, ou usar uma tecla.
- **Atenção:** a escolha vale só enquanto o jogo está aberto; não é salva em arquivo.

## O saque com `ESPAÇO` saiu (2026-12-30)

- **Por quê:** agora existe o menu, então não é preciso uma tecla para começar. A bola sai sozinha depois de cada gol, para o lado de quem sofreu o gol.
- **Alternativa:** manter o aviso piscando e esperar o `ESPAÇO`.
- **Atenção:** o reinício com `ESPAÇO` também saiu. Quem reinicia é o menu: a tela de vitória volta ao menu, e "Jogar" cria uma partida nova.

## Fonte do sistema no corpo do manual (2026-12-30)

- **Por quê:** a fonte em pixel do projeto (24 × 40) não é legível em frases longas. Título, botões e placar continuam em pixel.
- **Alternativa:** baixar uma fonte de pixel `.ttf` livre. Não foi feito: exigiria baixar um arquivo e conferir a licença.

## Git Flow com `main` como branch padrão (2026-11-16)

- **Por quê:** a `main` só recebe versões prontas, e o trabalho se junta na `develop`.
- **Alternativa:** usar a `develop` como branch padrão, o que fecharia as issues sozinho.
- **Atenção:** o `Closes` do PR não fecha a issue; ela é fechada à mão depois da mesclagem.
