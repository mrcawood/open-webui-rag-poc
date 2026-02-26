# WSL2 NFS Mount Troubleshooting

## Problem

NFS mount from WSL2 to NAS (192.168.50.115:/volume1/NAS) gets `Connection timed out` at the mountd/NFS stage, even though:
- `ping` and `rpcinfo -p` work
- `showmount -e` returns the export list

## Root Cause: WSL2 NAT + Possible Firewall

WSL2 uses NAT networking. Outbound packets from WSL are translated by Windows; return traffic must be forwarded back. Two issues can cause timeouts:

1. **Reserved port restriction** – NFS servers often require clients to connect from ports &lt; 1024. WSL2 NAT can use high ports, which some NFS servers reject (or delay).
2. **Windows Firewall** – May block return traffic from the NAS to WSL on NFS-related ports.

---

## Fix 1: Enable Mirrored Networking (Recommended)

Mirrored mode gives WSL the same network identity as Windows, so NFS traffic is direct and avoids NAT issues.

**Requirements:** Windows 11 22H2+ and WSL 2.0.9+

1. Create or edit `C:\Users\<You>\AppData\Local\Microsoft\WSL\.wslconfig`:

   ```ini
   [wsl2]
   networkingMode=mirrored
   ```

2. Restart WSL (in PowerShell):
   ```powershell
   wsl --shutdown
   ```
   Then reopen your WSL terminal.

3. Verify: `ip addr show eth0` – your WSL IP should match your Windows LAN IP (e.g. 192.168.50.x).

---

## Fix 2: Windows Firewall Rules (If Not Using Mirrored Mode)

Allow NFS traffic for the NAS subnet. Run **PowerShell as Administrator**:

```powershell
# Allow NFS traffic from NAS subnet to WSL
$nasSubnet = "192.168.50.0/24"
New-NetFirewallRule -DisplayName "NFS from NAS to WSL" `
  -Direction Inbound -RemoteAddress $nasSubnet `
  -Protocol TCP -LocalPort 111,2049,2048,875,20048 `
  -Action Allow
New-NetFirewallRule -DisplayName "NFS from NAS to WSL (UDP)" `
  -Direction Inbound -RemoteAddress $nasSubnet `
  -Protocol UDP -LocalPort 111,2049,2048,875,20048 `
  -Action Allow
```

Note: NFSv3 uses dynamic ports; the above covers common ones. If it still fails, try a broader rule:

```powershell
New-NetFirewallRule -DisplayName "NFS NAS - Allow all from subnet" `
  -Direction Inbound -RemoteAddress "192.168.50.0/24" -Action Allow
```

---

## Fix 3: Synology NFS Export – Allow Non‑Privileged Ports

**If you get `Connection timed out` even with mirrored networking**, the kernel NFS client may use non‑privileged source ports. Synology **rejects** these by default, which appears as a timeout.

1. DSM → Control Panel → Shared Folder → select the share → Edit.
2. NFS Permissions → Edit the rule for 192.168.50.0/24.
3. Enable **“Allow connections from non-privileged ports”** (or equivalent “insecure” option).
4. Save and re-export.

---

## Fix 4: Use noresvport Mount Option

Force the kernel to use high source ports. **Requires Fix 3** on the NAS.

```bash
sudo mount -v -o vers=3,proto=tcp,nolock,soft,timeo=10,noresvport 192.168.50.115:/volume1/NAS /srv/media
```

---

## Quick Checklist

| Step | Action |
|------|--------|
| 1 | Try **mirrored networking** first; it often fixes WSL+NFS. |
| 2 | **On NFS server: enable insecure / non-privileged ports** (critical for timeout fix). |
| 3 | On the NAS, enable “non-privileged ports” if you see access/permission errors after timeouts. |
| 4 | Mount with **noresvport**: `sudo mount -v -o vers=3,proto=tcp,nolock,soft,timeo=10,noresvport 192.168.50.115:/volume1/NAS /srv/media` |

---

## References

- [WSL networking](https://learn.microsoft.com/en-us/windows/wsl/networking)
- [NFS firewall ports](https://serverfault.com/questions/377170/which-ports-do-i-need-to-open-in-the-firewall-to-use-nfs)
- [NFS firewall ports](https://serverfault.com/questions/377170/which-ports-do-i-need-to-open-in-the-firewall-to-use-nfs)
