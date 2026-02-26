# Context: NFS Mount Attempt (2026-02-26)

## Task
Mount NFS share and copy `data/raw` (~13GB) to it.

## Known Facts
- **NAS:** 192.168.50.115
- **Export:** /volume1/NAS
- **Export ACL:** 192.168.50.0/24 (from `showmount -e`)
- **Client (WSL):** 192.168.50.45 — same subnet, not behind NAT
- **Mount point:** /srv/media

## What Works
- `ping 192.168.50.115` — succeeds
- `rpcinfo -p 192.168.50.115` — shows portmapper, nfs, mountd, nlockmgr
- `showmount -e 192.168.50.115` — returns /volume1/NAS
- `nc -zv 192.168.50.115 2049` — TCP to NFS port succeeds
- `nc -zv 192.168.50.115 2195` — TCP to mountd port succeeds

## What Fails
- NFS mount times out at prog 100003 (nfs) and prog 100005 (mountd)
- Error: `mount.nfs: mount(2): Connection timed out`
- Occurs for NFSv3 (tcp, udp) and NFSv4
- Raw TCP connect (nc) succeeds; RPC/mount protocol does not

## Tried (No Success)
- vers=3 with proto=tcp, soft, timeo variants, retrans, nolock
- vers=3 proto=udp
- vers=4, vers=4.2
- rsize/wsize options
- Script with 7 option combinations — each attempt times out

## Unknowns
- NAS vendor (Synology inferred from /volume1/ path — unconfirmed)
- Firewall on NAS or client
- Whether mountd RPC replies are blocked while nc/TCP connect works
- WSL-specific NFS behavior

## Artifacts Created
- `scripts/mount_nfs.sh` — multi-option mount retry script (LF line endings)
- `scripts/mount_nfs_and_copy_raw.sh` — full flow: install, fstab, mount, rsync
- `.gitattributes` — * text=auto eol=lf
- `docs/WSL_NFS_MOUNT.md` — WSL/firewall troubleshooting notes (assumed Synology)
- `docs/CONTEXT_NFS_MOUNT.md` — this file

## Reference fstab Line (from Another Server)
```
192.168.50.115:/volume1/NAS  /srv/media  nfs  vers=3,rw,noatime,_netdev,proto=tcp  0  0
```

## Constraints
- Assistant cannot run `sudo` (password required, no TTY)
- Files must use LF line endings for WSL bash (CRLF broke scripts earlier)

---

## Debug Run (2026-02-26)

### Diagnostics Passed
- **WSL network:** eth2 UP, 192.168.50.45/24 — mirrored mode (same LAN as Windows)
- **TCP:** 111, 2049, 2195 — all reachable
- **RPC NULL probes:** `rpcinfo -T tcp 192.168.50.115 100003 3` and `100005 1` both return "ready and waiting"
- **showmount -e:** Returns /volume1/NAS
- **Local stack:** mount.nfs present, rpcbind active, /srv/media exists

### Implication
RPC layer responds; previous "mountd/NFS timeout" may have been intermittent or resolved (mirrored networking, firewall change). **Next step:** run the mount manually:

```bash
sudo mount -v -o vers=3,proto=tcp,nolock,soft,timeo=10 192.168.50.115:/volume1/NAS /srv/media
```

### Artifact
- `scripts/nfs_diag.sh` — run `bash scripts/nfs_diag.sh` to re-check diagnostics (no sudo)
