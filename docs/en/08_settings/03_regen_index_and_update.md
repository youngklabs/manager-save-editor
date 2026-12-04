# Regen Origin DB · App Info · Updates

> **Where**: Left menu **Settings** › scroll down › **ABOUT** card / **Regen prediction** under **HOW TO USE** on the right  
> **Supported**: FMM26 / FMM27

## 1. The ABOUT card
| Item | Description |
|---|---|
| **Version** | Installed app version |
| **App name** | Manager Save Editor (for FMM27) |
| **Supported game** | Football Manager 27 Mobile |
| **Regen origin DB** | State of the regen-origin index. For example `2707 · 136,895 · Bundled` = index id · number of people · **bundled** in the app (the exact meaning of the first two numbers is internal, so it is not explained here) |
| **Contact** | Developer contact mail |

Development builds also show a **DEVELOPER INFO** card (unconfirmed club data); ordinary users do not see it.

## 2. What the regen origin is
A regen player is a newcomer the game creates by **inheriting the slot of a retired player.** The editor tracks who **originally held that slot** (the regen origin) and shows it on the regen tab.

| Item | Description |
|---|---|
| **Bundled index** | The origin list built from the stock game DB is bundled in the app (`Bundled`). Works at once with no setup |
| **Freshness check** | Checks whether the game was updated and its reference DB changed |
| **Reading from the device** | If needed, an index made on the device can be read |

## 3. How regen prediction works
- When you **first open** a save, the origin is found automatically by comparing with the bundled stock DB.
- After it is found, the app follows a **per-world record**, so the origin stays even if you later edit abilities, names or birth years.
- However, if the first save you open **already has regens and you applied an external DB patch**, some origins may not be found.

## 4. Career data files (Reset)
In app versions with a work folder, Settings shows a **Career data files › Reset** row. It lists the **saved career helper data (per-world regen records etc.)** and lets you delete them one by one (**Delete**) or all (**Delete all**).
- The currently open career is shown as `Currently open career`.
- Deleting removes that world's regen-origin record, which is compared again next time. **Save files are not touched.**

## 5. App updates
- The Google Play version shows an immediate-update prompt **on the start screen** when a new version exists (only when there are no changes).
- Cancelling that prompt can close the app. If the update check fails, it is ignored silently.
- Verification level: the Google Play immediate update was confirmed in code and build; **it was not verified on Play itself.**

## 6. Contact
Mail the **Contact** in ABOUT, or open the website with the **Manager Save Editor website** link on the right.
