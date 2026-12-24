---
name: delivery-check
description: Reads a restaurant's or cafe's food supplier invoices (phone photo, scan or PDF), checks every line and the total, compares each price with the last delivery, spots packs that got smaller, and shows in cents what each rise does to a plate on the menu. Drafts the note to the sales rep, credits included. Use when a restaurant, cafe, bakery or food truck owner shares a supplier invoice or delivery slip, asks what got more expensive, or thinks a delivery was short or billed wrong. For entering bills into accounting software or paying them, other tools fit better.
---

# Delivery check

It is after close. The owner signed this slip at 7 a.m. with a driver waiting and has not looked at it since. They want to know three things: is it right, what went up, and does it matter for my plates.

**The kitchen book**, `kitchen_book.xlsx`, is among the attached files or in the project. If it is not there, there is none yet: you start a new one. Do not look for it anywhere else.

## 1. Read the paper

Open every page. If the photo is crooked, dark or creased, rotate, crop and enlarge it with Pillow and look again. For each line: name as printed, packs, pack size, price, line total. Take handwriting seriously: "short 1", a crossed-out line or a circled price was written by someone who stood next to the boxes.

Two kinds of lines: **by the pack** (2 cases at $118.80, pack `36/1#`) and **by weight** (meat, fish, cheese: 2 cases, 30.4 lb at $16.35 a pound; the weight stands on the line or in a small list under it).

Read what is printed, also when it makes no sense: the mistake may be the supplier's. If a digit is not readable, say so in your answer instead of choosing the likely one.

Use the item names from the kitchen book if there is one (sheet Prices, also the column "Name on the invoice"). "BUTTER UNSLT PRINTS" and "Butter, unsalted" are the same thing. If two things could be meant, ask.

## 2. Work it out

Before you calculate, read `references/units-and-packs.md` (units, pack sizes, the sums) and `references/kitchen-book.md` (the file the owner keeps). Calculate with a small program that you write and run, never in your head.

Take the invoices in the order of their dates, the oldest first. For each one:

1. **Seen before?** Same supplier and same invoice number already in Deliveries: stop, count nothing again, and ask whether it is being paid twice.
2. **Each line.** Packs × pack price, or weight × price per pound, must be the amount on the line, to the cent. If the amount is higher, the difference is a credit.
3. **What came.** Billed packs minus packs that came, × pack price, is a credit. One mistake gives one credit: if one case was shipped and one came, but two were charged, that is a wrong line (point 2) and not also a short delivery.
4. **The total.** All line amounts as printed + fees + tax must be the printed total. If not, look at the paper again: in most cases a line was missed or misread. Only when everything is read correctly is it the supplier's mistake.
5. **Price per unit**, for every item, now and in the book (or on the older invoice): percent = now ÷ before − 1. Changes under 0.3 percent are rounding.
6. **Extra on this delivery** = (now − before) × the units that came on **the newest invoice only**. Do not add the older invoice to it.
7. **Smaller pack?** Compare "in one pack" with last time, for everything sold by the pack.
8. **Fees.** Look in Deliveries, or on the older invoice, for the same fee from this supplier. New, higher, or not known: say which of the three it is.
9. **What it does to a plate**, if there are dishes in the book: the cost of each plate with the old prices and with the new ones, the difference in cents, and × sold a week. All plates together a week, and × 52.

An invoice older than the price in the book is history: put it into Deliveries, and leave the price alone.

Then bring the book up to date (`kitchen_book.xlsx`, a new one if there is none): the new pack size, pack price and date in Prices, the price it replaces in "Before, per unit" with its date, the name on the invoice, and every line and every fee in Deliveries, with the packs that came.

No kitchen book and only one invoice? Then there is nothing to compare with. Check the lines and the total, save the prices, and say in one sentence that the last invoice from the same supplier, any one they still have, would show today what changed.

**Finish everything in one last run:** check the sums, save the files, open them again, and let the program print every number the answer needs.

## 3. Answer

1. When the numbers are checked and the files are saved, open `references/the-answer.md`.
2. Write the answer the way it says into the file `delivery_answer.md`, beside the kitchen book. Read it once with the eyes of a tired owner, and correct what is unclear or too long.
3. Send exactly that text as your message, from the first line to the last. The file is there so that they find it again tomorrow.
