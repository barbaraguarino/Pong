# Status (atualizado em 2026-12-30)

## Agora

- Issue 42 (refatorar as classes) concluída no PR 44: o `pong.py` tem 13 classes.
- O jogo tem: menu com 5 botões (Jogar, Como jogar, Ranking, Opções, Sair), tela "Como jogar", tela de opções com a escolha de mostrar o FPS, partida para 2 jogadores (raquetes, bola com ângulo sorteado, rebate com aceleração, gol, placar), tela de vitória que pisca com música, música no menu e na partida, e `ESC` para desistir da partida.
- O Ranking aparece no menu e ainda não faz nada.

## Próximos passos

1. Decidir se as telas migram para `Scene` e `SceneManager` do PPlay (a issue 42 propunha; não foi testado).
2. Escolha de 1 ou 2 jogadores (issue 11) e computador que segue a bola (issue 14).
3. Dificuldade, pausa e o restante do computador (issues 12, 13, 15 e 16).
4. Derrota e ranking, incluindo ligar o botão Ranking (issues 17 a 20).

O restante está nas issues abertas do GitHub.

## Dúvidas em aberto

- Migrar para `Scene` ou manter o `Jogo` com a tela atual numa string.

As decisões ficam em [`decisoes.md`](decisoes.md).
