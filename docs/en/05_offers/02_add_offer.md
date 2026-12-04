# Adding a New Offer (+ Add offer)

> **Where**: **Offers** › the green **+ Add offer** at the top right  
> **Supported versions**: FMM27 saves only

## 1. What this feature can do
It lets you put **one new transfer or loan offer** directly into the save. An offer is made by deciding four things: "who (offering club) · whom (player) · on what terms (fee · loan period · clauses) · at what point of progress (starting stage)". For example, use it for things like these.

| What you want | How to make it |
|---|---|
| Put in a **signing offer already confirmed**, which the game itself cannot do | Starting stage **Confirmed** + joining time **Immediately** |
| Set a **future contract (reserved transfer)** so the player comes to your team when the season ends | Starting stage **Confirmed** + joining time **At end of season** or **Next transfer window opening** |
| Send another club's player on a **loan offer** | Type **Loan** + set the loan period |
| Create a situation where AI clubs are **negotiating over this player** | Starting stage **Club negotiation** |
| Start with **player negotiation** for a free agent | A free agent has no club negotiation stage, so start with **Player negotiation** |

Input examples by scenario are gathered separately in the [Offer recipes](06_offer_recipes.md).

## 2. The flow at a glance
The new offer popup has **up to 2 pages**.

| Page | Name (English UI) | Content |
|---|---|---|
| **Page 1** | **Offer details** | Player · offering club · type · starting stage · joining time · fee · player in exchange · sell-on clause · buy-back amount |
| **Page 2** | **Player contract negotiation** | Squad status · weekly wage · contract start/expiry dates · release clauses |

- If the starting stage is **Club negotiation**, you **add directly on page 1**. At this stage only the clubs are negotiating, so no player contract is set.
- For the other starting stages (player negotiation · awaiting confirmation · confirmed) the button under page 1 becomes **Next ›**, and you check the contract terms on page 2 and then press **Add offer**.

## 3. Page 1 — Offer details
![New offer page 1: Tottenham offering for Haaland, starting at club negotiation](../../images/05_offers/02_add_step1_dialog.png)

The screen above is an input example of "Tottenham offers Manchester City's Haaland 120 million and starts with club negotiation".

### 3-1. Choosing the player (Player)
Tap the **Player** box to open the player search popup (**Find a player (free agents · other clubs)**). Type part of a name to narrow the candidates, and below each candidate the current club and CA are shown together. When you choose a player, **Current club** just below is filled in automatically. If the player has no club it shows **Free agent**.

![Player search popup](../../images/05_offers/02_add_player_picker.png)

### 3-2. Choosing the offering club (Offering club)
Tap the **Offering club** box to open the club search popup (**Search clubs**). **Your club is always pinned at the top**, so you can pick it right away when making your own signing offer. National teams cannot be chosen.

![Club search popup](../../images/05_offers/02_add_club_picker.png)

### 3-3. Type · starting stage · joining time
| Item | Choices | Description |
|---|---|---|
| **Type** | **Transfers** / **Loan** | Permanent transfer or loan. Changing the type resets all input below (fee · clauses · contract input). |
| **Starting stage** | See the table below | At which point of the negotiation the created offer starts |
| **Joining time** | See the table below | When the player joins the new club |

**Starting stage choices**

| Choice (English UI) | Meaning | When you can choose it |
|---|---|---|
| **Club negotiation** | The clubs are negotiating. The selling club is reviewing the offer | When the player has a club (not for a free agent) |
| **Player negotiation** | The clubs have agreed and contract terms are being discussed with the player | For permanent transfers (loans have no player negotiation stage) |
| **Awaiting confirmation** | The clubs and player have agreed, **just before you press the game's Finalize Deal button** | **Only when my club is the buyer or the seller** |
| **Confirmed** | The deal is confirmed and waiting for the player to join | Always |

**Joining time choices**

| Type | Choice | Meaning |
|---|---|---|
| Permanent | **Immediately** | Joins on the next advancing day once confirmed (waits until the window opens if the transfer window is closed) |
| | **At end of season** | Joins on the day the season ends → **future contract (reserved transfer)** |
| | **Next transfer window opening** | Joins the day the next transfer window opens → **future contract (reserved transfer)** |
| Loan · starting stage **Confirmed** | **Immediately** / **At end of season** | Immediately or at the end of the season |
| Loan · other stages | "Automatic when the window opens" (no input) | The game handles loans by itself when the window opens |

> "Joins when contract expires (pre-contract)" cannot be chosen for a new offer. It appears only on pre-contract offers the game has already made, shown as a fixed value.

### 3-4. Entering terms
The input boxes differ slightly by type.

**Permanent transfer (Transfers)**

| Item (English UI) | Description |
|---|---|
| **Fee** | The offered fee. Enter it in the currency and unit chosen in Settings. |
| **Player in exchange** | A **player in exchange** the offering club gives along with the fee. Once you choose the offering club you can pick from that club's squad, and clear it with the ✕ beside it. Not available for free agents. |
| **Sell-on clause (%)** | The **sell-on clause**: the share of the fee the selling club takes when this player is sold again later (0–100). Adjust with the −/+ buttons or type a number. |
| **Buy-back amount** | The **buy-back amount** at which the selling club can buy the player back later. Leave empty for none. Not available for free agents. |

**Loan**

| Item (English UI) | Description |
|---|---|
| **Loan period** | **Until end of season** or one of 1–12 months |
| **Loan fee** | The loan fee |
| **Loan wage share (%)** | The **wage share** the loaning club pays (0–100) |
| **Buy-out** | The amount to sign the player permanently during the loan (buy-out). Leave empty for none |
| **Recall allowed** | Whether the parent club can **recall** the loan midway (Yes/No) |

### 3-5. When you are blocked (yellow note under the input)
If the conditions do not fit, a yellow note appears at the bottom of the popup and **the add button is disabled**.

| Note text | Cause and fix |
|---|---|
| **Choose a player.** | You have not chosen a player yet. |
| **Choose a offering club.** | You have not chosen an offering club yet. |
| **The offering club is the player's current club.** | The player already belongs to that club. Choose a different club. |
| **A free agent cannot be offered on loan.** | A free agent cannot be signed on loan. Change the type to Transfers. |
| **There is already an offer in progress for this player from this club.** | An offer in progress already exists for the same player and club. Edit the existing offer. |
| **The player's contract record is unavailable.** | The player's current contract information could not be found in the save (checked for permanent transfers, and for loans when contract values are entered). |

## 4. Page 2 — Player contract negotiation
If the starting stage is **anything other than Club negotiation**, press **Next ›** to go to page 2. This screen sets the **contract** the offering club presents to the player. Initial values are taken from the player's **current contract**, and the contract start date is **today (the game date)**.

| Item (English UI) | Description |
|---|---|
| **Squad status** | Squad status: Key player / First team / Rotation / Backup / Hot prospect / Prospect / Not needed |
| **Weekly** | Weekly wage (follows the wage period display setting). For a **loan** it is **Wage (offering club share)** — the weekly wage the loaning club pays |
| **Contract start** | Contract start date (permanent transfers only) |
| **Contract expires** | Contract expiry date (permanent transfers only) |
| **Minimum release clause** | Minimum release clause amount (permanent transfers only) |
| **Relegation release clause** | Release clause amount on relegation (permanent transfers only) |

- For a loan you enter only status and wage share. The loan period and wage share ratio follow the page 1 values as they are.
- **If the contract expiry is earlier than the start**, the note "The end date cannot be earlier than the start date." appears and you cannot add.
- Going back to page 1 with **Previous** keeps the values you entered.

Finally press **Add offer** (**Apply** when editing) and the offer enters the list in a **pending save** state.

## 5. What happens after adding
1. The new offer appears in the **list** with a **Pending save** tag, and the top **Save** button shows the change count. As in the picture above, **View pending offers** lets you view only the pending offers.
2. Opening a pending offer shows the same three columns as a normal offer detail (offer details · player contract negotiation · negotiation outlook), and the header shows **Pending save**. Here you can use
   - **Edit entered values**: reopens the add popup to fix the terms.
   - **Cancel adding**: removes this offer from the list.
3. If you like it, press **Save**, check the content in the **review changes screen**, and save. The new offer is then **written as a new record** at the end of the save's offers table.
4. After you reload the saved save in FMM27 and **advance the date**, the game processes the offer.

![Detail screen of a pending offer (Korean UI) — Edit entered values · Cancel adding buttons](../../images/05_offers/03_pending_detail_buttons_ko.png)

## 6. Offers involving my club are treated by the game as "real negotiations"
If the offering club or selling club is **my club**, the editor automatically turns on a **"my club offer" flag** in the record. With this flag the game recognizes it as the user's real negotiation and processes it through **inbox news** and response stages. The behavior confirmed in the real game on a phone is as follows.

| Starting stage | Behavior confirmed in the game |
|---|---|
| **Awaiting confirmation** (my signing offer) | A day later the inbox gets **"Signing pending · response needed"** news, and pressing **Yes** completes the transfer. |
| **Club negotiation** (my signing offer) | The next day news arrives that the other club accepted, with a request to **respond to the contract offer**. |
| **Player negotiation** (my signing offer) | News arrives that the player agreed, followed by visa-related guidance. |
| Another club's offer to buy **my player** | News of the acceptance processing arrives. |

> The table above is the result of checking once each in the real game on a phone. **Not every combination has been verified through to the end in the game**, such as offers between AI clubs, future contracts (end of season · next opening), and loan offers. Back up important saves before testing, and tell us if you find odd behavior.

## 7. Good to know
- **Negotiations between AI clubs do not stay in one place for long.** Even if you put one in at club negotiation, as the game advances the date and it is accepted, it goes straight through player negotiation to confirmation. It is not suited to "freezing it in that state".
- **Joining happens only while the transfer window is open.** Even if you set the joining time to "Immediately", it waits until the window opens if it is closed.
- The editor does not block the offering club's **transfer budget · squad limit · transfer restrictions (league and nationality rules)**. Check the expected verdict in the [Negotiation outlook](04_negotiation_outlook.md) on the right. The game may not accept the deal under its rules.
- An offer you have saved is ended with **Discard offer** on the detail screen, **not deleted**. For details see [Editing offer terms · player contract negotiation](03_offer_and_contract_edit.md).
- If you will make many repeatedly, first make one, check on the detail screen that the values are what you want, and then extend with the same pattern.
