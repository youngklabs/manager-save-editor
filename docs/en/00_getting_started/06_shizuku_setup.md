# Graphics Link: Shizuku Setup (Faces · Logos · Kits · Competition Real Names)

> **Where**: Start screen / top bar **Link graphics** (when linked it shows **Graphics linked ●**)  
> **Supported**: Android 11 or later (not PC or iOS). **You can skip this if you do not use graphics.**

## 1. Why it is needed
Android security stops ordinary apps from reading `Android/data/com.netflix.NGP.FootballManagerMobile/files` (where the game's graphics `.fmf` files live). **Shizuku** lends that permission from inside the phone, and only apps you allow can use it.

| If linked | If not linked |
|---|---|
| Faces, logos and kits show as real images; replace/delete works; competition real names work | Default images are shown. **Editing the `.fms` (values, contracts, transfers, tactics …) works 100%** |

## 2. The link window
Pressing **Link graphics** shows a conditions list and notes.

![Graphics link window](../../images/00_getting_started/05_shizuku_graphics_modal.png)

When every light under **Conditions** on the right is on, the **Link** button becomes active.
| Condition | What to do |
|---|---|
| **Android 11 or later** | Check your device |
| **Shizuku app installed** | Install `Shizuku` from the store (free). **Install** next to the item opens the store |
| **Developer options on** | In Settings › About phone › Software information, tap **Build number 7 times** in a row (enter your PIN if asked). When `Developer options` appears at the bottom of Settings, you are done |
| **Wi-Fi connected** | Connect to Wi-Fi (Wi-Fi without internet works too) |
| **Wireless debugging on** | Settings › Developer options › turn on **Wireless debugging**. If asked to allow it on this network, tap **Allow** |
| **Shizuku running** | Start it following §3 |
| **Shizuku access granted to this app** | After **Link**, tap **Always allow** in the Shizuku prompt |
| **Graphics packs found** | Turns on when the game folder has `.fmf` packs |

## 3. Starting Shizuku (wireless debugging) — one time
1. Open the **Shizuku app** and tap **Pairing** under *Start via Wireless debugging*. The Wireless debugging screen of Developer options opens.
2. On the Wireless debugging screen tap **Pair device with pairing code**. A window with a **6-digit code** appears. **Do not close it.**
3. Swipe down from the top of the screen to open the **notification shade**. A Shizuku notification is waiting (for example "Pairing service found"; the wording varies by device).
4. Type the **6-digit code** from step 2 into the notification's **input field** and tap **Send**.
5. When a "pairing successful" notification appears, go back to the Shizuku app and tap **Start**. When it says "Shizuku is running", you are done.

> The code window can disappear if you leave the screen. Split-screen or pop-up view lets you keep Settings and the notification shade together. If you typed a wrong code or the window disappeared, tap step 2 again to get a new code.

## 4. Linking with the editor
When every light is on, press **Link** and tap **Always allow** in Shizuku's prompt. The status light changes to **Graphics linked ●**.
- Once linked, it stays linked when you reopen the editor **as long as Shizuku keeps running**.
- You can open the same window from both the start screen and the top bar of a save.

## 5. Pack recognition and analysis
The **Graphics analysis / Graphics packs found** area analyzes the `.fmf` files in the game folder and tells **Face pack / Logo pack / Kit pack** apart by their contents.
- File names and locations do not matter.
- If there are two or more of the same kind, the largest pack is used and the rest are marked `fmf files not in use`. Some screens offer **Use as faces / logos / kits** to choose by hand.
- A **Generated-face pack** is not used by the editor. If the kind cannot be told, it shows `Kind unknown`.
- If you have no pack, use **Download graphics packs (link)** in the window.

## 6. After restarting the phone
Restarting the phone **stops Shizuku.** Connect to Wi-Fi and just tap **Start** in the Shizuku app; you do not need to pair or allow the editor again. Once started, Shizuku keeps working even if you turn Wireless debugging off, but if you switch to a different Wi-Fi network you may need to turn Wireless debugging on again.

## 7. Troubleshooting
See "Graphics linked does not turn on" in the [FAQ](../10_faq/01_common_errors.md). Verification level: a procedure used on a real phone for linking, reading, replacing and deleting; screen wording differs by device.
