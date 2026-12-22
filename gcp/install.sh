#!/bin/bash
# 在谷歌云 xray VM 上 sudo 运行：bash install.sh 邮箱1 邮箱2
# 密码从实例元数据 lunes-pass-1 / lunes-pass-2 读取，存到 /etc/lunes/accounts（600）后请删除这两项元数据
set -e
RAW=https://raw.githubusercontent.com/yugecn/Lunes-login/main
apt-get update -qq
apt-get install -y -qq xvfb xdotool scrot fonts-noto-cjk python3-venv python3-tk python3-dev wget curl >/dev/null
if ! command -v google-chrome >/dev/null; then
  wget -4 -q -O /tmp/chrome.deb https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
  apt-get install -y -qq /tmp/chrome.deb >/dev/null; rm -f /tmp/chrome.deb
fi
mkdir -p /opt/lunes /var/lib/lunes /etc/lunes; chmod 700 /etc/lunes /var/lib/lunes
for f in app.py gcp/resi_url.py; do curl -4 -sfL "$RAW/$f" -o /opt/lunes/$(basename $f); done
curl -4 -sfL "$RAW/gcp/lunes-run" -o /usr/local/sbin/lunes-run; chmod 755 /usr/local/sbin/lunes-run
[ -d /opt/lunes/venv ] || python3 -m venv /opt/lunes/venv
/opt/lunes/venv/bin/pip install -q seleniumbase pproxy requests
md(){ curl -sf -H 'Metadata-Flavor: Google' "http://169.254.169.254/computeMetadata/v1/instance/attributes/$1"; }
: > /etc/lunes/accounts; chmod 600 /etc/lunes/accounts
n=0; for e in "$@"; do n=$((n+1)); p=$(md lunes-pass-$n) || { echo "缺少元数据 lunes-pass-$n"; exit 1; }; echo "$n|$e|$p" >> /etc/lunes/accounts; done
printf 'CRON_TZ=UTC\n17 2 * * * root /usr/local/sbin/lunes-run\n47 7 * * * root /usr/local/sbin/lunes-run\n' > /etc/cron.d/lunes; chmod 644 /etc/cron.d/lunes
python3 /opt/lunes/resi_url.py | sed 's/#.*/#***/'
echo INSTALL_OK
