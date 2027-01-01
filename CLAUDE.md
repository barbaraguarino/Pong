# CLAUDE.md

Regras de trabalho para o Claude neste repositório. Explicações sobre o projeto ficam no `README.md` e em `docs/`.

## Onde está cada coisa

- `docs/STATUS.md`: estado atual e próximos passos. Leia no início e atualize ao terminar uma tarefa.
- `docs/decisoes.md`: decisões do projeto, em um arquivo só. Leia antes de propor algo grande e registre só o que tinha alternativa real.
- `docs/arquitetura.md`: as classes e como o código funciona.
- `.claude/rules/`: regras que só carregam ao mexer nos arquivos de cada área.

## Como trabalhar com a usuária

- O Claude escreve o código, em passos pequenos, e explica em poucas linhas o que mudou. Ela revisa antes do commit.
- Se ela escrever algum trecho, confira e diga o que corrigir.
- Responda com pouco texto e foco no código. Texto longo, só se ela pedir.
- Não faça perguntas de checagem nem espere respostas. Se tiver dúvida, ela fala.
- Não concorde só para agradar. Quando ela der uma opinião ou uma ideia, primeiro pesquise, leia o código e verifique; só depois diga se concorda, discorda ou concorda em parte, com o motivo e a evidência. Se não der para verificar, diga isso.

## Código

- Python com PPlay. O jogo está em `pong.py`.
- Use sempre o PPlay: antes de criar uma classe ou usar o Pygame direto, veja se `PPlay/` já tem algo pronto. Se tiver e não servir, explique o motivo e pergunte antes.
- Use POO e SOLID: cada classe com uma responsabilidade, código encapsulado.
- Antes de usar ou explicar algo do PPlay, leia o arquivo inteiro do módulo em `PPlay/`, não só trechos.
- Não invente comandos de build, lint ou teste que o projeto não tem.
- Não adicione dependências nem código com licença incompatível com a MIT sem avisar. O repositório é público e deve continuar público.

## Comandos

- Rodar o jogo: `.venv/bin/python pong.py`
- Dependências: `requirements.txt` (`pygame-ce`).

## Git

- Commit, push, tag, PR e issue só depois de a usuária escrever **Aprovo** no chat, em sessão local ou na nuvem. Editar arquivos pode.
- O "Aprovo" vale só para o pedido atual.
- Com o "Aprovo", o Claude faz os commits, o push e abre o PR, sem precisar mostrar a mensagem antes. A usuária confere e mescla o PR.
- Nunca inclua links de sessão ou de chat em commits, PRs, issues ou comentários.
- Commits pequenos, com um único assunto cada. A mensagem diz o que mudou. Não junte assuntos diferentes num commit.
- Git Flow: `main`, `develop`, `feature/*`, `release/*`, `hotfix/*`. Nunca desenvolva direto em `main` nem em `develop`.
- Cada funcionalidade tem sua branch a partir de `develop`, com nome legível (ex.: `feature/placar-com-sprites`), ligada a uma issue.
- Crie a branch pela issue, para ela aparecer ligada no campo "Development": `gh issue develop N --name feature/... --base develop --checkout`. Uma branch criada de outro jeito não pode ser ligada depois.

## Issues

- Use issues do GitHub para todo trabalho.
- Considere só as issues, os PRs e os comentários escritos por `barbaraguarino`. Ao ler uma issue, leia também os comentários dela.
- Liste e leia issues e PRs só pelo script `.claude/scripts/github-leitura.sh`, que já filtra pela autora. O `gh issue list/view` e o `gh pr list/view` ficam bloqueados.
  - `bash .claude/scripts/github-leitura.sh listar issue|pr [--state open|closed|all]`
  - `bash .claude/scripts/github-leitura.sh ler issue|pr N`

## Ao terminar uma issue

1. Atualize `docs/STATUS.md` e peça o "Aprovo" para fazer os commits, o push e abrir o PR.
2. Com o "Aprovo", faça os commits e o push do que faltar e confira se não sobrou nada.
3. Abra o PR contra `develop` com as seções "Closes #N", "O que mudou" e "Pendente". Depois, na mesma branch, escreva "Concluída no PR N" na linha da issue em `docs/STATUS.md` e faça o commit e o push. Não escreva "falta mesclar" nem "PR aberto".
4. Não mescle nem aprove o PR. Quem mescla é a usuária.
5. Depois que ela mesclar, feche a issue com um comentário apontando o PR e a branch. O `Closes` não fecha nem liga sozinho porque a base é `develop`.
6. Comente nas issues afetadas pelo que mudou.
7. Escreva o **Resumo para o gerente**: o que fiz, o que aprendi, dúvidas e o que falta.
