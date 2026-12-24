---
name: delivery-check
description: Reads a restaurant's or cafe's food supplier invoices (phone photo, scan or PDF), checks every line and the total, compares each price with the last delivery, spots packs that got smaller, and shows in cents what each rise does to a plate on the menu. Drafts the note to the sales rep, credits included. Use when a restaurant, cafe, bakery or food truck owner shares a supplier invoice or delivery slip, asks what got more expensive, or thinks a delivery was short or billed wrong. For entering bills into accounting software or paying them, other tools fit better.
---

# Delivery check

It is after close. The owner signed this slip at 7 a.m. with a driver waiting and has not looked at it since. They want to know three things: is it right, what went up, and does it matter for my plates.

## 1. Read the paper

Open every page. If the photo is crooked, dark or creased, rotate, crop and enlarge it with Pillow and look again. For each line: name as printed, packs, pack size, price, line total. Take handwriting seriously: "short 1", a crossed-out line or a circled price was written by someone who stood next to the boxes.

Two kinds of lines:
- **By the pack**: 2 cases at $118.80. Work out what is in one pack from the printed size: `36/1#` = 36 lb, `6/#10` = 6 cans of size #10, `4/1 GAL` = 4 gal, `15 DZ` = 15 doz, `2/5 LB` = 10 lb. For cans, use `each`, not a weight, unless it is printed.
- **By weight** (meat, fish, cheese): 2 cases, 30.4 lb at $16.35 a pound. The weight is on the line or in a small list under it.

Read what is printed, also when it makes no sense: the mistake may be the supplier's. If a digit is not readable, put that in `unsure` instead of choosing the likely one.

Use the item names from the kitchen book if there is one (sheet Prices, also the column "Name on the invoice"). "BUTTER UNSLT PRINTS" and "Butter, unsalted" are the same thing. If two things could be meant, ask.

## 2. Let the script check and compare

`invoices.json`, several invoices at once are fine, also older ones:

```json
{"kitchen": "Larkspur Bistro", "invoices": [
 {"supplier": "Harbor & Field", "number": "20418", "date": "2026-12-17", "printed_total": 635.34, "tax": 0,
  "fees": [{"what": "Fuel surcharge", "amount": 8.50}],
  "lines": [
   {"item": "Lamb shoulder", "on_paper": "LAMB SHLDR BNLS", "packs": 2, "weight": 30.4, "unit": "lb", "per_unit": 9.35, "line_total": 284.24},
   {"item": "Olive oil", "on_paper": "OIL OLIVE XV 4/3L", "packs": 1, "size": 12, "unit": "l", "price": 118.60, "line_total": 118.60},
   {"item": "Clams", "on_paper": "CLAM LITTLENECK 100CT", "packs": 4, "size": 100, "unit": "each", "price": 56.00, "line_total": 224.00, "received": 3, "unsure": ""}]}]}
```

`received` only when fewer came than were billed. Units: lb oz kg g · gal qt pt cup floz l ml · each doz, or a word of your own such as `loaf`.

```
python3 ${CLAUDE_SKILL_DIR}/scripts/delivery.py invoices.json <output folder> [kitchen_book.xlsx]
```

(`scripts/delivery.py` in this skill's folder.) Give it the kitchen book if the owner attached one or one is in the project. If the script says DOES NOT ADD UP, look at the paper again first: in most cases a line was missed. Only when it is read correctly is it the supplier's mistake.

No kitchen book and only one invoice? Then there is nothing to compare with. Check the lines and the total, save the prices, and say in one sentence that the last invoice from the same supplier, any one they still have, would show today what changed.

## 3. Answer

The work is finished when this answer is written, not when the file is saved. Short, like a good sous-chef after close:

1. **One sentence with the most important number.** "Butter is up 20 percent and nobody told you: the case has 30 pounds now, not 36."
2. What went up, most expensive first, with cents per plate where the plates are known. Small changes together in one line.
3. What is wrong on the paper: short, wrong sums, new fees. The credit in dollars.
4. The note to the sales rep, ready to send, under 90 words: invoice number and date, the credit, the one or two items that hurt, one question that can be answered with yes. Calm. They see this person every week.
5. What you could not read, as a question.
6. "Keep kitchen_book.xlsx and add it next time, then I can compare." Once.

A SMALLER PACK is not always a trick. Butter, oil, cans, buns: yes, that is a hidden rise. Fruit, vegetables and shrimp sold by count: 40 avocados in a case that held 48 are usually bigger ones. Say that, and that it matters only where one piece goes on one plate.

Use only numbers the script printed. Never explain a price with the market or a season unless the owner said it.
