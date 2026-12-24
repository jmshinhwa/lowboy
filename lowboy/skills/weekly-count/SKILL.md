---
name: weekly-count
description: Finds what is missing from a restaurant's or cafe's shelves in dollars. Takes the inventory count (photo of the count sheet, notes or a file), adds what was delivered, compares it with what the sold dishes should have used, and names the items where the difference is, such as six pounds of ribeye. Use when someone running a kitchen has done a stock count, asks why food cost is high or where the meat, cheese or alcohol goes, or shares count sheets together with sales by dish.
---

# Weekly count

Everybody counts. Almost nobody does the second half: compare what is gone with what the sold plates should have used. That is where the ribeye is.

Used = opening count + bought − closing count. Missing = used − what the plates needed − what was written down as waste.

**The kitchen book**, `kitchen_book.xlsx`, is among the attached files or in the project. If it is not there, there is none yet: you start a new one. Do not look for it anywhere else.

## 1. Collect

- **Closing count**: the new one. Handwritten sheets are normal: "1.5 cs", "half a bag", "3 + 2". Turn it into an amount and a unit with the pack size from the kitchen book. If you cannot tell whether a number is a 1 or a 7, ask about that one item, and go on with the rest.
- **Opening count**: the last one. It is in the kitchen book (sheet Counts) if they have sent one before.
- **Bought**: from the deliveries in the book, or from the invoices of that week.
- **Sold**: plates per dish, from the register report. Match the names to the dishes in the book. Modifiers and staff meals count too if they are written down.
- **Waste**: what is on the waste sheet.

The recipes have to be in the kitchen book (skill plate-cost does that). Without them there is no "should", only "used". Then say so and take the five most expensive items first: their recipes are enough to find most of the money.

## 2. Work it out

Before you calculate, read `references/units-and-packs.md` (units, pack sizes, the sums) and `references/kitchen-book.md` (the file the owner keeps). Calculate with a small program that you write and run, never in your head.

**The dates first.** The week begins the day after the opening count and ends on the day of the closing count. Deliveries on the day of the opening count belong to the week before, deliveries on the day of the closing count to this one. Check that the sales report covers the same days.

For each item that was counted both times, in the unit it is bought in:

1. **Used** = opening + bought − closing.
2. **Plates needed** = for every dish sold: plates × amount from the shelf (trim included, house-made things taken apart into what is in them), added up over all dishes.
3. **Missing** = used − plates needed − what was written down as waste.
4. **In money** = missing × price per unit. **In percent** = missing ÷ plates needed.

How to read it:
- Missing more than 3 percent of what the plates needed **and** more than $5: talk about it. Everything else is counting noise.
- **Less than nothing** by more than 5 percent: there is more on the shelf than there can be. A miscount, a delivery that is not in the book, or a recipe that says more than the plate gets. Look at Usable in the book too: a percentage that is too low makes the plates need more than they do. Sort this out before you talk about what is missing, because the other numbers may be wrong for the same reason.
- An item that no recipe uses: say how much is gone and that nobody can judge it. A dish that was sold and has no recipe: say so, what went into it shows up as missing.
- Food cost of the week, if you have the food sales: used × price per unit of everything counted ÷ food sales. Say that it covers only what was counted.

Write `Weekly_count.xlsx` with one sheet, **Missing**, in the look of the kitchen book, the most money first: Item · Unit · Opening · Bought · Closing · Used (formula) · Plates needed · Written down as waste · Missing (formula) · Price per unit · Missing in money (formula), and the sum of the amounts above zero under it.

Then put both counts into the kitchen book, each under the day it was taken, and the plates sold into "Sold a week" if the count covers about a week. An item without a price is counted all the same.

**Finish everything in one last run:** check the sums, save the files, open them again, and let the program print every number the answer needs.

## 3. Answer

1. When the numbers are checked and the files are saved, open `references/the-answer.md`.
2. Write the answer the way it says into the file `count_answer.md`, beside the kitchen book. Read it once with the eyes of a tired owner, and correct what is unclear or too long.
3. Send exactly that text as your message, from the first line to the last. The file is there so that they find it again tomorrow.
