# Gtudi VPN Windows build

The source project is [AmneziaVPN](https://github.com/amnezia-vpn/amnezia-client). This repository provides an experimental dark-purple visual rebrand and a Windows build workflow.

## Upload to GitHub

1. Open your `t0931023-art/GtudiVPN` repository.
2. Select **Add file → Upload files** and upload `README.md`, `scripts/apply_branding.py` and `.github/workflows/build-windows.yml` preserving the folder paths. If the browser upload flattens nested folders, use **Add file → Create new file** and type each full path (with `/`) to create the folders.
3. Go to **Actions → Build Gtudi VPN for Windows → Run workflow**.
4. Once the job succeeds, open its **Artifacts** and download **GtudiVPN-Windows-x64**.

## Notes

- The build has **not** been run or validated. Dependency changes upstream may require updates.
- Installer files may still use AmneziaVPN filenames or internal identities; branding affects UI only.
- The full AmneziaVPN application includes additional services, drivers and DLLs. Do not expect a standalone single executable.
- No VPN servers, account service, premium payments or Telegram bot are included.
- Upstream source is cloned from `dev` at build time. Review the source and applicable AmneziaVPN license before distribution.
- Never commit VPN credentials, Telegram tokens or API secrets.
