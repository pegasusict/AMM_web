#!/usr/bin/env bash
set -Eeuo pipefail

SERVICE="amm_web.service"
BRANCH="${1:-main}"
BASE_DIR="/home/pegasus/AMM_web_prod"
VENV_DIR="$BASE_DIR/.venv"
LOG_FILE="$BASE_DIR/update.log"

exec > >(tee -a "$LOG_FILE") 2>&1

echo "==== $(date) :: Updating AMM ($BRANCH) ===="

cd "$BASE_DIR"

########################################
# Hard reset git repo
########################################

echo "Fetching latest from origin..."
git fetch origin

echo "Resetting to origin/$BRANCH..."
git checkout "$BRANCH"
git reset --hard "origin/$BRANCH"

echo "Cleaning untracked files..."
git clean -fd

echo "Purging stash..."
git stash clear || true

########################################
# Check venv
########################################

if [[ ! -f "$VENV_DIR/bin/python" ]]; then
    echo "ERROR: .venv not found in project root."
    exit 1
fi

########################################
# Sync dependencies using venv
########################################

echo "Synchronizing dependencies..."
"$VENV_DIR/bin/uv" sync --frozen

########################################
# Rebuild Reflex
########################################

echo "Purging .reflex and .web..."
rm -rf .reflex .web

echo "Exporting Reflex production build..."
"$VENV_DIR/bin/reflex" export

########################################
# Restart service
########################################

echo "Restarting $SERVICE..."
systemctl restart "$SERVICE"
sleep 3

echo "Service status:"
systemctl --no-pager --full status "$SERVICE"

echo "==== $(date) :: Update complete ===="
