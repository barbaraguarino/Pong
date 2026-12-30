# Decisões

Só entram escolhas que mudam o projeto e tinham alternativa real, em poucas linhas. Se uma decisão mudar, atualize o texto dela e diga o que valia antes; o histórico completo fica no Git. Os detalhes de como o código funciona ficam em [`arquitetura.md`](arquitetura.md).

## PPlay antes de código próprio (2026-12-12)

- **Por quê:** é a biblioteca usada na disciplina, e aproveitar o que ela já tem evita criar classes repetidas.
- **Alternativa:** usar o Pygame direto ou criar classes próprias, só quando o PPlay não servir.
- **Atenção:** as telas antigas (`Tela` e `GerenciadorDeTelas`) foram criadas antes desta decisão e saíram na issue 42. O PPlay tem `Scene` e `SceneManager`, que **não foram usados** na nova divisão (ver abaixo).

## Classes refeitas do zero, 13 em vez de 15 (2026-12-30, issue 42)

- **Por quê:** a Barbara sentia classes demais e soltas. O caminho da tecla W passava por 6 classes, 4 delas só repassando a chamada.
- **O que mudou:** `Bola` e `Raquete` herdam de `Elemento`, que herda de `Sprite` do PPlay e sabe se centralizar. `Jogador` tem a `Raquete`; saíram `Controle`, `Tela`, `GerenciadorDeTelas`, `Quadra`, `Aviso` e `AvisoVencedor`. O `Jogo` guarda a tela atual e o caminho do W ficou em 3 saltos: `Jogo` → `Partida` → `Jogador` → `Raquete`.
- **Alternativa:** a proposta original da issue (15 para 11 classes, com `Scene` e `SceneManager`). **Não foi testada nesta rodada:** a divisão foi construída funcionalidade por funcionalidade com a Barbara. Pendente: decidir se as telas migram para `Scene` (o `loop()` dela não recebe `dt`).
- **Atenção:** a contagem caiu pouco (15 para 13), mas as classes têm um papel claro e há menos repasse.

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
