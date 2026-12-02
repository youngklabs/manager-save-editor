# Graphics Link (Shizuku) Setup

> **Path**: Start Screen or Top Bar › **Graphics linked / Link graphics**  
> **Supported**: Android (requires Shizuku)

## 1. What You Can Do
On Android 11+, normal apps cannot read `Android/data/com.netflix.NGP.FootballManagerMobile/files`. Linking **Shizuku** lets MSE read and edit your installed `.fmf` graphics packs (faces, logos, kits) and competition real-name files (`changes.txt`).

## 2. Screen Overview
![Shizuku Graphics Modal](../../images/00_getting_started/05_shizuku_graphics_modal.png)

| Indicator | UI Label | Meaning |
|---|---|---|
| Green dot | **Graphics linked ●** | Shizuku permission active and `.fmf` packs detected |
| Inactive | **Link graphics** | Shizuku not running or not authorized (all `.fms` edits still work normally) |

## 3. Step-by-Step Guide
1. Install **Shizuku** and start the service via Wireless Debugging.
2. Tap **Link graphics** in MSE and grant permission when prompted.
3. MSE scans the game folder and identifies face, logo, and kit `.fmf` packs automatically by their contents (filenames and subfolders do not matter; if multiple packs of the same type exist, the largest pack is used).
