# Status (atualizado em 2027-01-01)

## Agora

- Issue 42 (refatorar as classes) concluída no PR 44: o `pong.py` tem 13 classes.
- O jogo tem: menu com 5 botões (Jogar, Como jogar, Ranking, Opções, Sair), tela "Como jogar", tela de opções com a escolha de mostrar o FPS, escolha de 1 ou 2 jogadores, partida (raquetes, bola com ângulo sorteado, rebate com aceleração, gol, placar), tela de vitória que pisca com música, música no menu e na partida, e `ESC` para desistir da partida.
- Issue 47 (telas com `Scene` e `SceneManager`) feita na branch `feature/telas-com-scene`. Testada sem janela, com teclas simuladas, e conferida pela Barbara; concluída no PR 48.
- Issue 11 (escolha de 1 ou 2 jogadores) feita na branch `feature/escolha-de-modo`. Testada sem janela, com teclas simuladas; falta a Barbara conferir teclas e som e mesclar o PR. Com 1 jogador, a raquete da direita fica parada.
- O Ranking aparece no menu e ainda não faz nada.

## Próximos passos

1. Computador que segue a bola (issue 14).
2. Dificuldade, pausa e o restante do computador (issues 12, 13, 15 e 16).
3. Derrota e ranking, incluindo ligar o botão Ranking (issues 17 a 20).

O restante está nas issues abertas do GitHub.

As decisões ficam em [`decisoes.md`](decisoes.md).
