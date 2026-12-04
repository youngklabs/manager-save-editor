# Offer Recipes (Future Contracts · Club Negotiation · Loans · Trades …)

> **Where**: **Offers**  
> **Supported versions**: FMM27 saves only  
> Where the earlier documents explained "what each box means", this one covers **"how to enter things when you want to do X"**.

## 0. Before reading
**Verification level marks**

| Mark | Meaning |
|---|---|
| ✅ **Checked in game** | A combination where the saved file was loaded and played in the real game on a phone and the behavior was observed |
| 🔧 **Verified on PC** | The saved save was re-read in the editor and the values were confirmed to have gone in exactly. No check of playing the date through to the end in the game yet |

**Common preparation**
1. Load the save and **back up the original**.
2. The examples below are based on an FMM27 save (2026.09.01, managing Tottenham). Player and club names are only examples and you can follow the same steps in any save.
3. After adding an offer you must do **Save → review changes → save** to write it to the save, and after loading it in the game you must **advance the date** for the offer to be processed.
4. If the game's transfer window is **closed**, joining waits until the window opens.

---

## Recipe 1. Future contract (reserved transfer) — "come to our team when the season ends"
🔧 **Verified on PC**

**Situation**: Not right now, but you want a prospect from another club to be agreed to join your team **on the day the season ends**.

**Inputs**

| Box | Value |
|---|---|
| Player | The player to sign |
| Offering club | My club |
| Type | **Transfers** |
| Starting stage | **Confirmed** |
| Joining time | **At end of season** (or **Next transfer window opening**) |
| Fee | The fee to agree |
| Sell-on clause (%) | A sell-on clause if needed |

**Steps**
1. **Offers › + Add offer**
2. Choose the player → choose the offering club → set type, starting stage, joining time → enter the fee
3. When the button changes to **Next ›**, press it to go to page 2
4. Set **Squad status** (e.g. Hot prospect), **Weekly** (wage), **Contract start/expires**, and release clauses. The default contract start is today (the game date), and it will not add if the expiry is earlier than the start.
5. **Add offer** → **Save** → review changes and save

**How to check**
- In the list the offer you just made shows as **Pending save**. After saving you can gather them with the filter `Joining method contains Future`.
- The detail's **Detail** line shows text like "waiting for end of season to join".

![List filtered by Joining method = Future (Korean UI)](../../images/05_offers/01_filter_future_result_ko.png)

**Changing it later**
- To bring joining forward → set **Joining time** in the detail to **Immediately** (keep Stage as Confirmed)
- To cancel it entirely → **Discard offer** → *Rejected by bidding club* or *Just discard*

> **Tip**: reserved transfers already in the game (such as a loaned player's permanent transfer next season) can also be viewed at once with the same **Joining method = Future** filter. Offers with a set date show it, like `joins 2027.07.01`.

---

## Recipe 2. Club negotiation — "have AI clubs negotiating over this player"
🔧 **Verified on PC** (how AI-vs-AI processing ends in the game is not yet checked by advancing)

**Situation**: You want to create a situation where another club is negotiating to buy your ace. Or you want to stage a rival club snatching a signing target.

**Inputs (selling club = the player's current club, offering club = the other side)**

| Box | Value |
|---|---|
| Player | The player to negotiate over |
| Offering club | The AI club that will make the offer |
| Type | **Transfers** |
| Starting stage | **Club negotiation** |
| Fee | The offered fee |
| Player in exchange | (Optional) a player in exchange |

**Steps**
1. Enter the values above and **Add offer** (club negotiation is added directly on page 1)
2. Open the one you just put in with **View pending offers** in the list
3. Check the right **NEGOTIATION OUTLOOK**.
   - **Min. acceptable fee**: the lower bound the selling club will accept
   - **Current offer too low / passes / Depends on competing reaction**: whether the current amount passes
   - **Player interest**: whether the player will agree
4. Adjust the amount, raising or lowering it until it reads **passes**
5. Save

![Negotiation outlook: example of Current offer too low / Will refuse](../../images/05_offers/03_detail_pending_en.png)

**Reading example** (the real values on the screen above)
When Tottenham offered **£120M** for Haaland (Manchester City, market value about £167.8M), it showed **Min. acceptable fee about £287.5M**, **Current offer too low**, and **Player interest = Will refuse**. If put in as it is, this offer is likely to be rejected. Use it by raising the amount or changing the club or the player.

**Note**
- Negotiations between AI clubs are **moved on to the next stage right away as the game advances the date**. It is not for leaving something stopped in club negotiation for long.

---

## Recipe 3. Put my signing offer in as "club negotiation"
✅ **Checked in game** (real game on a phone, 2026-11-26)

**Situation**: You want to put your club's signing offer into the club negotiation state from the editor, with the same effect as making a transfer offer inside the game.

**Inputs**

| Box | Value |
|---|---|
| Offering club | **My club** (top of the club picker) |
| Starting stage | **Club negotiation** |
| The rest | Player, fee, etc. |

For offers involving my club the editor automatically turns on a **"my club offer" flag**. With this flag the game processes it as a real negotiation.

**What happens in the game**
1. Load the saved file and **advance one day**
2. The inbox gets news that **the other club accepted**, and a response is required to **offer the player a contract**
3. Send the contract offer as in a usual negotiation to finish

> Note: a my-club offer without this flag is simply ended by the game the next day (confirmed by experiment). The editor automatically turns on the flag for offers involving my club, so you do not have to worry about it.

---

## Recipe 4. Put it in as "awaiting confirmation" (just before Finalize Deal) and finish the signing in a day
✅ **Checked in game** (real game on a phone, 2026-11-26)

**Situation**: You want to skip the club and player negotiations and reach the state where you only need to press the game's **Finalize Deal** button.

**Inputs**

| Box | Value |
|---|---|
| Offering club | **My club** |
| Starting stage | **Awaiting confirmation** (selectable only when my club is involved) |
| Joining time | Immediately etc. |
| Fee | The fee |

**Steps**
1. Enter page 1 → **Next ›**
2. On page 2 set status, wage, contract period and **Add offer**
3. Save → load in the game → **advance one day**
4. The inbox gets **"Signing pending · response needed"** news
5. Press **Yes** and **the transfer completes**

---

## Recipe 5. Start from player negotiation — "the clubs agreed, so just set the contract terms"
🔧 **Verified on PC**; when my club is involved ✅ **Checked in game** (player agreement news and visa guidance confirmed)

**Inputs**

| Box | Value |
|---|---|
| Type | **Transfers** (loans have no such stage) |
| Starting stage | **Player negotiation** |
| Page 2 | **Squad status = Key player**, **Weekly = the wage you want**, **Contract expires = 2031-06-30**, etc. |

**Points**
- It skips club negotiation, so the selling club cannot refuse and only the player's contract remains.
- On an offer already made, changing **Stage** in the detail to **Player negotiation** has the same effect (club negotiation → player negotiation). Then column 2 **PLAYER CONTRACT NEGOTIATION** becomes active and you can edit the wage and contract period.

---

## Recipe 6. Signing a free agent (FA)
🔧 **Verified on PC**

**Situation**: You want to bring a free agent whose contract ended to your club.

**Characteristics**
- If the player is a free agent there is **no selling club**, so the starting stage has no **Club negotiation**. Start at **Player negotiation** or **Confirmed**.
- Fee, exchange player, sell-on clause, and buy-back inputs are hidden.
- A loan cannot be used for a free agent ("A free agent cannot be offered on loan.").

**Inputs**

| Box | Value |
|---|---|
| Player | A free agent (Free agent in the player search) |
| Offering club | My club |
| Starting stage | **Player negotiation** |
| Page 2 | Status, wage, contract period |

**Expiring-contract players (pre-contract)** are offers the game already creates. In the list you can gather them with the filter `Joining method = When contract expires`. These offers have the joining time fixed to "when contract expires" and can only be chosen up to Confirmed.

---

## Recipe 7. Loan offer
🔧 **Verified on PC**

**Situation**: You want to send your prospect on loan to another club, or bring another club's player in on loan.

**Inputs (loan-in example)**

| Box | Value |
|---|---|
| Type | **Loan** |
| Starting stage | **Club negotiation** or **Confirmed** |
| Loan period | Until end of season, or 6 months, etc. |
| Loan fee | The loan fee |
| Loan wage share (%) | The wage share we pay (e.g. 100) |
| Buy-out | (Optional) the amount to sign permanently during the loan |
| Recall allowed | Yes / No |

**Things to know**
- A loan has **no Player negotiation stage**. The starting stage list shows Club negotiation and Confirmed, and for a loan involving my club, Awaiting confirmation too.
- If you start at **Confirmed**, choose the joining time from **Immediately / At end of season**. At other stages it is "Automatic when the window opens", and the game processes it when the transfer window opens.
- On page 2 you enter only **Squad status** and **Wage (offering club share)**.

---

## Recipe 8. Player exchange (trade)
🔧 **Verified on PC**

**Situation**: You want to give one of your players, instead of (or together with) a fee, and receive the other club's player.

**Steps**
1. Choose the offering club (my club) first. Then when you tap **Player in exchange**, **my club's squad** appears as candidates.
2. In **Player in exchange**, choose the player to give.
3. Enter the extra cash in **Fee** (0 is fine).
4. In the detail check **Min. acceptable fee** and **Player interest** to estimate whether the selling club will accept.

> If you change the offering club, an exchange player you already chose is **cleared automatically** (because they no longer belong to that club).

---

## Recipe 9. Setting sell-on and buy-back clauses
🔧 **Verified on PC**

| What you want | Input |
|---|---|
| Let the original club take **20% of the fee** when the signed player is sold later | **Sell-on clause (%) = 20** |
| Set a **price at which the original club can buy back** later | **Buy-back amount = amount** |
| Set the **permanent signing price** during a loan in advance | **Buy-out = amount** |

Enter all of them on page 1, or edit them in **column 1** of an existing offer's detail.

---

## Recipe 10. Selling your own player at a high price — comparing offers
🔧 **Verified on PC**

1. In the list, filter `Selling club = my club`
2. Sort the offers on your players by **Amount**
3. Open each offer and compare **Max. offerable fee** and **Player interest**
4. Raise the offer from the club with the highest ceiling to **Confirmed**, and **Discard offer** the rest
5. Offers where another club wants to buy my player involve my club, so advancing one day in the game brings **acceptance processing news** ✅ **Checked in game**

---

## Recipe 11. Cleaning up offers
| What you want | How |
|---|---|
| Remove just one | **Discard offer** in the detail → choose a reason |
| Cancel a discard (before saving) | **Undo discard** in the detail |
| Cancel an offer you just added (before saving) | **Cancel adding** in the pending-save detail |
| Clean up many at once | Narrow targets with filters → **Bulk edit** → **Discard offer** → Preview → Apply ([details](05_bulk_offer_edit.md)) |
| Cancel everything you changed in the editor | The top **Reset** |

---

## FAQ
**Q. I added an offer but it does not show in the game.**  
Check that you saved (Save) and wrote it to the save file, and that you **imported and then loaded** the saved file in the game. The game processes offers only after you load and **advance the date**.

**Q. I set joining to "Immediately" but the player does not come.**  
The transfer window is most likely closed. Joining happens only while the window is open.

**Q. My signing offer disappeared without news.**  
For the game to treat my club's offer as a real negotiation, the editor must turn on the "my club offer" flag. Try making the offer again in the latest version of the app, and if the same symptom persists, contact us.

**Q. Can I make an offer for a club with an insufficient budget?**  
The editor does not block budget, squad limits, or transfer restrictions. Instead the **negotiation outlook** shows the transfer budget left, squad, and transfer restriction information, so first check whether the deal can go through under the rules.

**Q. The negotiation outlook numbers differ from the game screen.**  
The editor's values are **predictions** that port the game's calculation, and some inputs are approximations. Use them as a reference for direction (pass / fall short).
