# bash скрпит для запуска python-скрипта для crontab


#!/bin/bash

# start="2025-04-21 16:10"
# now="2025-04-21 16:10"

# if [ "$now" -ge "$start" ]; then
#     echo "сработает?"
# fi

# cd /home/adil/Documents/whatsapp-script
# source myenv/bin/activate
# echo "=== запускаю скрипт ==="
# python3 snake.py
# echo "=== скрипт завершен ==="

#!/usr/bin/env bash
#set -euo pipefail

# === Настройки ===
WORKDIR="/home/adil/Documents/whatsapp-script"
SCRIPT="sel-created-chat-what.py"
LOGDIR="$WORKDIR/logs"
LOGFILE="$LOGDIR/$(date '+%Y-%m-%d').log"

WORKDIR="/home/adil/Documents/whatsapp-script"
SCRIPT="sel-created-chat-what.py"
LOGDIR="$WORKDIR/logs"
LOGFILE="$LOGDIR/$(date '+%Y-%m-%d').log"

# === Подготовка ===
mkdir -p "$LOGDIR"
cd "$WORKDIR"

source /home/adil/myenv/bin/activate

# === Функции логирования ===
log()   { echo "[$(date '+%Y-%m-%d %H:%M:%S')] [INFO] $*" | tee -a "$LOGFILE"; }
error() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] [ERROR] $*" | tee -a "$LOGFILE" >&2; }

# === Основная часть ===
log "Запускаю скрипт $SCRIPT"

if python3 "$SCRIPT" >> "$LOGFILE" 2>&1; then
    log "Скрипт $SCRIPT завершился успешно"
else
    error "Скрипт $SCRIPT завершился с ошибкой"
fi
