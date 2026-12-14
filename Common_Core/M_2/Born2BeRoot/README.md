*This project has been created as part of the 42 curriculum by hde-albu.*

# Born2BeRoot

## Description
**Born2BeRoot** is a system administration project focused on configuring and hardening a headless Debian server inside a VirtualBox virtual machine. The goal is to build a secure, minimal server environment from the ground up using encrypted LVM partitioning, strict UFW firewall rules, hardened SSH access on port `4242`, strong PAM password policies, restricted `sudo` privileges with session logging, AppArmor mandatory access control, and an automated Bash monitoring script scheduled via `cron`.

---

## Project Architecture & Design Choices

### 1. Virtualization & Operating System
- **Hypervisor (VirtualBox):** Type 2 hypervisor sharing host hardware resources.
- **OS Choice (Debian):** Selected for its stability, lightweight installation without a graphical interface, and vast available documentation.
- **Package Management (`apt` vs. `aptitude`):** Both are Debian package tools; **`apt`** is purely command-line and lightweight, while **`aptitude`** adds an interactive terminal menu (TUI) and a smarter dependency conflict resolver.

### 2. Encrypted Partitioning (LUKS + LVM)
- **LVM:** Logical Volume Management creates virtual, resizable storage volumes by gathering physical disks into flexible layers (unlike standard partitions with fixed boundaries):
  - **Physical Volume (PV):** Raw disks or partitions initialized for LVM.
  - **Volume Group (VG):** Storage pool formed by combining one or more PVs.
  - **Logical Volume (LV):** Virtual partitions carved out of a VG, formatted with a filesystem.
- **LUKS:** It provides full-disk encryption beneath LVM logical volumes (`/`, `/home`, `swap`).
- **Unencrypted `/boot`:** Keeps the bootloader separate to load the kernel. Once loaded into memory, it requests LUKS decryption.

### 3. Security Policies & Access Control
- **AppArmor:** Kernel-level MAC (Mandatory Access Control) using file-path-based profiles to restrict what resources a program can access, preventing users or compromised processes from overriding system security policies.
- **Network & SSH:** UFW blocks all traffic except port `4242`; `sshd` runs on port `4242` with no root login.
- **User & Group Management:** User `hde-albu` belongs to `user42` and `sudo`; hostname is set to `hde-albu42`.
- **Password Policy:** Configured via `/etc/login.defs` and `libpam-pwquality`.
- **Hardened `sudo`:** Limited attempts, custom error, real terminal (TTY) required, and session input/output logging.

### 4. Technical Comparisons

| Debian | Rocky Linux |
| :--- | :--- |
| **Community-driven**, prioritized for extreme stability and wide documentation. | **Enterprise-focused**, built directly from Red Hat Enterprise Linux (RHEL) source code and dependent on its ecosystem. |
| **`.deb`** packages managed via **`apt`** (CLI) and **`aptitude`** (TUI + conflict resolver). | **`.rpm`** packages managed primarily through the **`dnf`** command-line tool. |
| **AppArmor:** MAC restricting programs via **file paths** (simpler profiles). | **SELinux:** MAC assigning **security labels/contexts** to files, processes, and ports. |
| **UFW:** Simple command-line tool for managing host-level port rules. | **firewalld:** Dynamic firewall using **network zones** without dropping connections. |

<br>

| VirtualBox | UTM |
| :--- | :--- |
| Cross-platform **Type 2** hypervisor built primarily for x86_64 PCs (Windows, Linux, Intel Macs). | **Type 2** hypervisor built specifically for **macOS** and Apple Silicon (M-series) using QEMU. |
| Runs on top of a host OS (unlike **Type 1** bare-metal hypervisors like KVM/ESXi). | Also runs on top of a host OS (**Type 2**), offering native ARM virtualization and x86 emulation on Macs. |

---

## Instructions

### 1. Pre-Boot Signature Check (Host Machine)
```bash
sha1sum Born2BeRoot.vdi
```

### 2. OS & Storage, No-GUI & AppArmor
```bash
cat /etc/os-release
lsblk

dpkg -l | grep -E "xorg|wayland"

sudo aa-status
sudo service apparmor status
```

### 3. Users/Groups, Hostname & Password Policy
```bash
getent group <group_name>
sudo adduser <new_user>
sudo adduser <new_user> <group_name>

hostnamectl
sudo nano /etc/hosts
sudo nano /etc/hostname
sudo reboot

sudo chage -l <user_name>
cat /etc/login.defs
cat /etc/pam.d/common-password
```

### 4. Hardened `sudo`
```bash
sudo sudo -V
sudo cat /etc/sudoers.d/sudo_config
sudo cat /var/log/sudo/sudo_log
sudo ls -la /var/log/sudo
```

### 5. Network, SSH & UFW Rules
```bash
# Inside VM
ss -ta

sudo service ssh status
sudo cat /etc/ssh/sshd_config

sudo service ufw status
sudo ufw status numbered
sudo ufw allow 4242

# Outside VM
ssh -p 4241 <user_name>@localhost
```

### 6. `cron` & Monitoring
```bash
sudo crontab -l
cat /usr/local/bin/monitoring.sh
sudo service cron stop
sudo service cron start
```

---

## Resources
- [Born2BeRoot Community Guide](https://noreply.gitbook.io/born2beroot/)
- Command `--help` documentation & [Debian Online Manual Pages](https://debian.org) (`sudoers`, `pam_pwquality`, `chage`, `crontab`, `lsblk`, `ss`, `vmstat`)
- [Debian Administrator's Handbook](https://debian.org)
- [Debian Wiki: Uncomplicated Firewall (UFW)](https://debian.org)
- [Debian Wiki: AppArmor](https://debian.org)
- **AI Usage:** An AI assistant was used strictly as a Socratic study partner, syntax troubleshooter, and mock peer evaluator to rehearse audit checks without generating copy-paste system configurations or commands.