#!/usr/bin/env bash
# Hook PreToolUse: bloqueia merge e push destrutivo em qualquer forma do comando
# (ex.: git -C . merge), que as regras "deny" do settings.json não pegam.
# Quem mescla é a usuária (CLAUDE.md, seção "Ao terminar uma issue").
#
# Sem dependências externas (não usa jq). Sai com 0 para permitir e com 2 para bloquear.

entrada="$(cat)"

comando="$(printf '%s' "$entrada" | grep -oE '"command"[[:space:]]*:[[:space:]]*"([^"\\]|\\.)*"' | head -n1 | sed -E 's/^"command"[[:space:]]*:[[:space:]]*"//; s/"$//')"
[ -z "$comando" ] && exit 0

# Opções globais do git antes do subcomando (-C pasta, -c chave=valor, --git-dir=...).
opcoes_git='([[:space:]]+(-C|-c|--git-dir|--work-tree)([[:space:]]+|=)[^[:space:]]+|[[:space:]]+--no-pager|[[:space:]]+-P)*'
git_sub="(^|[^[:alnum:]_.-])git${opcoes_git}[[:space:]]+"
fim='([^[:alnum:]_-]|$)'

declare -A proibidos=(
  ["git merge"]="${git_sub}merge${fim}"
  ["gh pr merge"]="(^|[^[:alnum:]_.-])gh([[:space:]]+(-R|--repo)([[:space:]]+|=)[^[:space:]]+)*[[:space:]]+pr[[:space:]]+merge${fim}"
  ["merge pela API do GitHub"]="gh[[:space:]]+api[^;&|]*pulls/[0-9]+/merge"
  ["push forçado ou que apaga branch"]="${git_sub}push[^;&|]*([[:space:]](--force|--force-with-lease|--force-if-includes|--delete|--mirror|-f|-d)([[:space:]=]|$)|[[:space:]][+:][^[:space:]])"
)

for nome in "${!proibidos[@]}"; do
  if printf '%s' "$comando" | grep -qE "${proibidos[$nome]}"; then
    echo "Bloqueado: $nome não é permitido ao Claude. Quem mescla e mexe no histórico remoto é a usuária." >&2
    exit 2
  fi
done

exit 0
