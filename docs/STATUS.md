# Status (atualizado em 2027-01-01)

## Agora

- Issue 42 (refatorar as classes) concluída no PR 44: o `pong.py` ficou com 13 classes (hoje são 14).
- O jogo tem: menu com 5 botões (Jogar, Como jogar, Ranking, Opções, Sair), tela "Como jogar", tela de opções com a escolha de mostrar o FPS, escolha de 1 ou 2 jogadores, partida (raquetes, bola com ângulo sorteado na saída, rebate com ângulo pelo ponto da batida e aceleração, gol, placar), tela de vitória que pisca com música, música no menu e na partida, e `ESC` para desistir da partida.
- Issue 47 (telas com `Scene` e `SceneManager`) feita na branch `feature/telas-com-scene`. Testada sem janela, com teclas simuladas, e conferida pela Barbara; concluída no PR 48.
- Issue 11 (escolha de 1 ou 2 jogadores) feita na branch `feature/escolha-de-modo`. Concluída no PR 49.
- Issue 14 (computador que segue a bola) feita na branch `feature/ia-segue-a-bola`. Testada sem janela; a Barbara jogou e aprovou a perseguição, e falta conferir o passeio. Concluída no PR 50.
- Issue 51 (ângulo pelo ponto da batida) feita na branch `feature/angulo-do-rebate`. Testada e medida sem janela; falta a Barbara conferir no jogo e abrir o PR.
- Com 1 jogador, se o computador vencer, a tela mostra "jogador 2 venceu".
- O Ranking aparece no menu e ainda não faz nada.

## Próximos passos

1. Dificuldade, pausa e o restante do computador (issues 12, 13, 15 e 16).
2. Derrota e ranking, incluindo ligar o botão Ranking (issues 17 a 20).

O restante está nas issues abertas do GitHub.

As decisões ficam em [`decisoes.md`](decisoes.md).
