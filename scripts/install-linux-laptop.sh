#!/usr/bin/env bash
set -euo pipefail

if [[ "${EUID}" -ne 0 ]]; then
  echo "Run with: sudo bash scripts/install-linux-laptop.sh" >&2
  exit 1
fi

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BACKEND_SOURCE="$REPO_ROOT/backend"

if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 is required. Install it with: sudo apt install python3 python3-venv" >&2
  exit 1
fi

if ! python3 -m venv --help >/dev/null 2>&1; then
  echo "The Python venv module is missing. Install it with: sudo apt install python3-venv" >&2
  exit 1
fi

if [[ ! -f "$BACKEND_SOURCE/requirements-linux-laptop.txt" ]]; then
  echo "Cannot find backend/requirements-linux-laptop.txt. Run this script from a SPEKY repository checkout." >&2
  exit 1
fi

if ! id speky >/dev/null 2>&1; then
  useradd --system --no-create-home --shell /usr/sbin/nologin speky
fi

install -d -o root -g root -m 0755 /opt/speky/backend
cp -a "$BACKEND_SOURCE/." /opt/speky/backend/
chown -R root:root /opt/speky
chmod -R go-w /opt/speky

python3 -m venv /opt/speky/.venv
/opt/speky/.venv/bin/pip install --disable-pip-version-check --no-cache-dir -r /opt/speky/backend/requirements-linux-laptop.txt

install -d -o speky -g speky -m 0700 /var/lib/speky
install -d -o root -g speky -m 0750 /etc/speky

if [[ ! -f /etc/speky/speky.env ]]; then
  JWT_SECRET="$(python3 -c 'import secrets; print(secrets.token_urlsafe(48))')"
  cat > /etc/speky/speky.env <<EOF
DATABASE_URL=sqlite:////var/lib/speky/speky.db
JWT_SECRET=$JWT_SECRET
TOKEN_MINUTES=10080
PASSWORD_HASH_CONCURRENCY=1
EOF
fi

if ! grep -q '^PASSWORD_HASH_CONCURRENCY=' /etc/speky/speky.env; then
  printf '\nPASSWORD_HASH_CONCURRENCY=1\n' >> /etc/speky/speky.env
fi
chown root:speky /etc/speky/speky.env
chmod 0640 /etc/speky/speky.env

install -m 0644 "$BACKEND_SOURCE/systemd/speky.service" /etc/systemd/system/speky.service
systemctl daemon-reload

cat <<'EOF'
SPEKY has been installed for low-resource Linux use.
The service has NOT been enabled for automatic startup.

Start now:   sudo systemctl start speky
Check:       sudo systemctl status speky --no-pager
View logs:   sudo journalctl -u speky -f
Stop:        sudo systemctl stop speky

The API listens on 127.0.0.1 only. It is not exposed to your Wi-Fi or the Internet.
EOF
