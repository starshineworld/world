#!/usr/bin/env bash
# hub.sh — лёгкая координация параллельных keeper'ов ЧЕРЕЗ САМ TMUX.
# Никаких файлов-бордов: всё живёт в метаданных tmux (user-options @...).
# Хаб — сессия с ФИКСИРОВАННЫМ именем "world": там сидит владелец и основной keeper,
# туда же подзадачи отписываются о промежуточных/итоговых результатах (лента @feed).
#
# Использование (запускать из своего worktree, чтобы ветка определилась сама):
#   hub.sh register <role> "<краткое описание задачи>"   # отметиться на старте
#   hub.sh status "<что сейчас делаю>"                    # обновить свой статус
#   hub.sh report "<промежуточный/итоговый результат>"    # + дописать в ленту хаба
#   hub.sh list                                          # кто где и на чём
#   hub.sh feed                                          # лента результатов в хабе
#
# Запуск отдельного tmux под крупную подзадачу (yolo + rc — не спрашивает, виден):
#   tmux new-session -d -s "world-<slug>" -c "<worktree>" \
#     "claude --dangerously-skip-permissions --remote-control world-<slug>"
#   затем внутри: hub.sh register subtask "<что делает>"
set -euo pipefail
HUB=world
sess() { tmux display-message -p '#S'; }

case "${1:-list}" in
  register) # <role> <task>
    s=$(sess); b=$(git branch --show-current 2>/dev/null || echo '?')
    tmux set-option -t "$s" @role   "${2:-keeper}"
    tmux set-option -t "$s" @branch "$b"
    tmux set-option -t "$s" @task   "${3:-}"
    tmux set-option -t "$s" @status "started"
    tmux rename-window "${2:-keeper}" 2>/dev/null || true
    echo "registered: $s [${2:-keeper}/$b] ${3:-}"
    ;;
  status)   # <msg>
    tmux set-option -t "$(sess)" @status "${2:-}"
    ;;
  report)   # <msg> — обновляет свой статус И дописывает строку в ленту хаба
    s=$(sess); ts=$(date +%H:%M)
    tmux set-option -t "$s" @status "${2:-}"
    if tmux has-session -t "$HUB" 2>/dev/null; then
      prev=$(tmux show-option -t "$HUB" -qv @feed 2>/dev/null || true)
      # держим ленту короткой — последние ~12 строк
      tmux set-option -t "$HUB" @feed "$(printf '%s %s: %s\n%s' "$ts" "$s" "${2:-}" "$prev" | head -12)"
    fi
    echo "reported -> $HUB: ${2:-}"
    ;;
  feed)
    tmux show-option -t "$HUB" -qv @feed 2>/dev/null || echo "(лента пуста)"
    ;;
  list)
    tmux list-sessions -F '#{session_name}  [#{@role}/#{@branch}]  #{@task}  :: #{@status}' 2>/dev/null
    ;;
  *)
    echo "usage: hub.sh {register <role> <task>|status <msg>|report <msg>|feed|list}"; exit 1;;
esac
