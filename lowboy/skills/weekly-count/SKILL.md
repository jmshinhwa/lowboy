---
name: weekly-count
description: Finds what is missing from a restaurant's or cafe's shelves in dollars. Takes the inventory count (photo of the count sheet, notes or a file), adds what was delivered, compares it with what the sold dishes should have used, and names the items where the difference is, such as six pounds of ribeye. Use when someone running a kitchen has done a stock count, asks why food cost is high or where the meat, cheese or alcohol goes, or shares count sheets together with sales by dish.
---

# Weekly count

Everybody counts. Almost nobody does the second half: compare what is gone with what the sold plates should have used. That is where the ribeye is.

Used = opening count + bought − closing count. Missing = used − what the plates needed − what was written down as waste.

## 1. Collect

- **Closing count**: the new one. Handwritten sheets are normal: "1.5 cs", "half a bag", "3 + 2". Turn it into an amount and a unit with the pack size from the kitchen book. If you cannot tell whether a number is a 1 or a 7, ask about that one item, and go on with the rest.
- **Opening count**: the last one. The script takes it from the kitchen book if it is there.
- **Bought**: from the deliveries in the book, or from the invoices of that week.
- **Sold**: plates per dish, from the register report. Match the names to the dishes in the book. Modifiers and staff meals count too if they are written down.
- **Waste**: what is on the waste sheet.

The recipes have to be in the kitchen book (skill plate-cost does that). Without them there is no "should", only "used". Then say so and take the five most expensive items first: their recipes are enough to find most of the money.

## 2. Let the script calculate

`count.json`:

```json
{"kitchen": "Larkspur Bistro", "from": "2026-12-14", "to": "2026-12-20", "food_sales": 6120,
 "opening": [{"item": "Lamb shoulder", "amount": 28, "unit": "lb"}],
 "closing": [{"item": "Lamb shoulder", "amount": 8, "unit": "lb"}],
 "sold": [{"dish": "Lamb plate", "count": 48}],
 "waste": [{"item": "Lamb shoulder", "amount": 1, "unit": "lb", "why": "burnt"}]}
```

Leave out `opening` or `bought` and the script takes them from the book. `from` is the first day after the opening count, `to` the day of the closing count.

```
python3 ${CLAUDE_SKILL_DIR}/scripts/count.py count.json <output folder> [kitchen_book.xlsx]
```

(`scripts/count.py` in this skill's folder.) It writes `Weekly_count.xlsx` and saves the count in the kitchen book.

If something shows as MORE THAN POSSIBLE, there is more on the shelf than there can be: a miscount, a delivery that is not in the book, or a recipe that uses less than it says. Look at the `Usable` column in the book too: a percentage that is too low makes the plates need more than they do. Sort that out before you talk about what is missing, because the other numbers may be wrong for the same reason.

## 3. Answer

The work is finished when this answer is written, not when the file is saved.

1. **The biggest item, in pounds and in dollars**, and the sum of everything missing.
2. The next two or three, if they are worth talking about. Everything under a few dollars is counting noise: say "the rest is fine" and leave it.
3. **How to find it, in the order that is quickest to check**: weigh five portions as they leave the board · count that item again tonight · look at the invoice, did all of it come? (what was billed and never came shows up here as missing) · ask what was thrown away and not written down. Say which one the numbers point to: 13 percent more on every steak looks like portions, one round amount looks like a case that was not delivered or not counted.
4. What it is in a year if it goes on like this. Once, without drama.
5. What could not be judged: dishes without a recipe, items not counted.

Never write that somebody is stealing. The numbers show that it is gone, not who or why. The owner has to work with these people tomorrow.
