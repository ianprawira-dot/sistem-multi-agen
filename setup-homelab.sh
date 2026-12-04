#!/usr/bin/env bash
# setup-homelab.sh — penyiapan awal homelab T480 (Ubuntu Server 24.04 LTS)
#
# Dijalankan SEKALI oleh Cosmo via SSH setelah T480 terhubung Tailscale:
#   sudo bash setup-homelab.sh
#
# Sifatnya idempoten sebisa mungkin: aman dijalankan ulang.
# Tidak memasang layanan aplikasi (Gitea/bus pesan menyusul terpisah),
# hanya fondasi: keamanan dasar, Docker, Cockpit, baterai, lid, update.
set -euo pipefail

log() { printf '\n==> %s\n' "$*"; }

if [[ $EUID -ne 0 ]]; then
  echo "Jalankan dengan sudo: sudo bash setup-homelab.sh" >&2
  exit 1
fi

if ! grep -qi '^ID=ubuntu' /etc/os-release; then
  echo "Script ini untuk Ubuntu Server. Sistem terdeteksi bukan Ubuntu — berhenti." >&2
  exit 1
fi

TARGET_USER="${SUDO_USER:-$(logname 2>/dev/null || echo ubuntu)}"
log "User utama: $TARGET_USER"

log "Update daftar paket dan pasang perkakas dasar"
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y curl git htop tmux ufw fail2ban unattended-upgrades \
  cockpit tlp fwupd ca-certificates gnupg

log "Update firmware (termasuk Thunderbolt T480 — target NVM 20+)"
# fwupdmgr bisa keluar non-nol bila tidak ada update; itu bukan kegagalan.
fwupdmgr refresh --force || true
fwupdmgr get-updates || true
fwupdmgr update -y || true
if [[ -r /sys/bus/thunderbolt/devices/0-0/nvm_version ]]; then
  echo "Versi NVM Thunderbolt saat ini: $(cat /sys/bus/thunderbolt/devices/0-0/nvm_version)"
fi

log "Pasang Docker Engine + Compose dari repo resmi Docker"
install -m 0755 -d /etc/apt/keyrings
if [[ ! -f /etc/apt/keyrings/docker.asc ]]; then
  curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
  chmod a+r /etc/apt/keyrings/docker.asc
fi
CODENAME="$(. /etc/os-release && echo "$VERSION_CODENAME")"
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $CODENAME stable" \
  > /etc/apt/sources.list.d/docker.list
apt-get update
apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
systemctl enable --now docker
usermod -aG docker "$TARGET_USER"

log "Aktifkan Cockpit (dashboard web di port 9090, hanya lewat Tailscale)"
systemctl enable --now cockpit.socket

log "Firewall: tolak masuk secara bawaan, izinkan SSH + antarmuka Tailscale"
ufw default deny incoming
ufw default allow outgoing
ufw allow OpenSSH
if ip link show tailscale0 >/dev/null 2>&1; then
  ufw allow in on tailscale0
else
  echo "tailscale0 belum ada — aturan Tailscale dilewati; jalankan ulang script setelah Tailscale aktif."
fi
ufw --force enable
systemctl enable --now fail2ban

log "Update keamanan otomatis"
dpkg-reconfigure -f noninteractive unattended-upgrades || true
systemctl enable --now unattended-upgrades

log "Tutup layar tidak membuat server tidur"
mkdir -p /etc/systemd/logind.conf.d
cat > /etc/systemd/logind.conf.d/homelab.conf <<'EOF'
[Login]
HandleLidSwitch=ignore
HandleLidSwitchExternalPower=ignore
HandleLidSwitchDocked=ignore
EOF
systemctl restart systemd-logind || true

log "Batas cas baterai 70-80% agar awet menyala 24/7 (TLP, ThinkPad)"
# TLP memakai START/STOP_CHARGE_THRESH_BAT0/BAT1 untuk ThinkPad.
if grep -q '^START_CHARGE_THRESH_BAT0' /etc/tlp.conf; then
  sed -i 's/^START_CHARGE_THRESH_BAT0=.*/START_CHARGE_THRESH_BAT0=70/' /etc/tlp.conf
  sed -i 's/^STOP_CHARGE_THRESH_BAT0=.*/STOP_CHARGE_THRESH_BAT0=80/' /etc/tlp.conf
else
  {
    echo 'START_CHARGE_THRESH_BAT0=70'
    echo 'STOP_CHARGE_THRESH_BAT0=80'
    echo 'START_CHARGE_THRESH_BAT1=70'
    echo 'STOP_CHARGE_THRESH_BAT1=80'
  } >> /etc/tlp.conf
fi
systemctl enable --now tlp || true
tlp start || true

log "Folder homelab"
mkdir -p /srv/homelab/{gitea,bus,backup,compose}
chown -R "$TARGET_USER:$TARGET_USER" /srv/homelab

log "Ringkasan"
echo "Hostname : $(hostname)"
echo "Docker   : $(docker --version 2>/dev/null || echo 'belum terpasang')"
echo "Compose  : $(docker compose version 2>/dev/null || echo 'belum terpasang')"
echo "Cockpit  : https://$(hostname):9090 (lewat Tailscale)"
free -h | head -n 2
df -h / | tail -n 1
echo
echo "Langkah berikut (Cosmo): pasang layanan Fase 2 di /srv/homelab/compose,"
echo "lalu uji manager -> worker -> laporan 8+1 end-to-end."
echo "Catatan: user $TARGET_USER perlu login ulang agar grup docker aktif."
