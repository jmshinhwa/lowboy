---
name: next-order
description: Turns what is on the shelf and the plates a restaurant or cafe expects to sell into a supplier order in whole cases, one list for each supplier with a text ready to send. Uses the recipes, pack sizes and last prices in the kitchen book. Use when someone running a kitchen asks what to order for the weekend, tomorrow or a party, shares a shelf count before ordering, or wants the order text for a food supplier. For shops that resell finished products by SKU, a stock planner fits better.
---

# Next order

Orders get written at the walk-in door with a phone in one hand, from memory. That is how there are two cases of cream on Monday and no potatoes on Saturday.

**The kitchen book**, `kitchen_book.xlsx`, is among the attached files or in the project. If it is not there, there is none yet: you start a new one. Do not look for it anywhere else.

## 1. Collect

- **What is there**: tonight's count, a photo of the shelf sheet, or the last count in the kitchen book. If it is older than two days, ask for the five items that are gone first instead of a full count.
- **What is expected**: plates per dish for the days until the next delivery. From the owner, from last week's sales, from bookings. If they only say "a normal weekend", take the numbers sold last week from the book, split them by the days, and show them so that they can correct them.
- **What is on its way**, and what they want to have in any case ("Keep on hand" in the book).
- **A little extra**: 10 percent unless they say otherwise. Fish and herbs less.

## 2. Work it out

Before you calculate, read `references/units-and-packs.md` (units, pack sizes, the sums) and `references/kitchen-book.md` (the file the owner keeps). Calculate with a small program that you write and run, never in your head. You need the kitchen book with recipes and pack sizes.

For each item, in the unit it is bought in:

1. **Needed** = for every dish: plates expected × amount from the shelf (trim included, house-made things taken apart), all dishes together, and the little extra on top. If "Keep on hand" in the book is higher, take that.
2. **Short** = needed − on the shelf − on its way. Zero or less: not in the order.
3. **Packs** = short ÷ what is in one pack, always up to the next whole pack.
4. **Costs** = packs × last pack price. **Left over** = packs × pack − short.

Items the plates need and nobody counted: do not hide them and do not quietly order them. List them with the amount needed and ask. Items without a pack size or price: the same.

Look at the left-overs with your own head. If a whole case is bought for two pounds and the rest spoils, say it: a smaller case, the shop around the corner, or one plate less on the menu may be better.

Look at the shelf too. If there is more of something tonight than at the last count and no delivery in between, one of the two numbers is wrong. Ask.

Write `Order_sheet.xlsx` with one sheet, **Order**, in the look of the kitchen book: Supplier · Item · Needed · On the shelf · Coming · Short (formula) · Unit · In one pack · Packs to order · Pack price · Costs (formula) · Left over (formula), and the sum of the costs under it. If tonight's shelf was counted, write it into the sheet Counts of the kitchen book under today's date.

**Finish everything in one last run:** check the sums, save the files, open them again, and let the program print every number the answer needs.

## 3. Answer

1. When the numbers are checked and the files are saved, open `references/the-answer.md`.
2. Write the answer the way it says into the file `order_answer.md`, beside the kitchen book. Read it once with the eyes of a tired owner, and correct what is unclear or too long.
3. Send exactly that text as your message, from the first line to the last. The file is there so that they find it again tomorrow.
