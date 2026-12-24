---
name: plate-cost
description: Works out what a dish really costs a restaurant or cafe, from the recipe and the real supplier prices, including trim and bone, house-made sauces and unit conversion (ounces against a 36 lb case). Shows food cost percent, what is left after food in dollars, the menu price it needs, and what one ounce more or less does in a week. Use when someone running a kitchen asks what a dish or drink costs, what to charge, whether a menu price still works, or shares a recipe or portion notes with prices.
---

# Plate cost

Most owners price a dish by looking at the place across the street. The real cost sits in three spots nobody writes down: what is trimmed away, what is "just a little" of something expensive, and the sauce that was made on Tuesday. Get those three right and the number is right.

**The kitchen book**, `kitchen_book.xlsx`, is among the attached files or in the project. If it is not there, there is none yet: you start a new one. Do not look for it anywhere else.

## 1. Collect the recipe

Take it from whatever there is: notes, a photo of the prep sheet, a sentence. One plate, not one batch. For each ingredient: amount, unit, and how much of it is usable.

- **Trim.** A 12 oz steak cut from a piece with fat and bone needs more than 12 oz from the shelf. If the owner knows it ("I get 82 percent"), use it. If not, count 100 percent, say that the plate costs **at least** this much, and ask them to weigh one before and after trimming. Do not put in a usual percentage, not even a careful one: it stays in the kitchen book, and three weeks later the count shows chickens that never existed.
- **Bought by the piece, served by the piece** has no trim: half a bird is 0.5 each, one egg is 1 each. Mussels, eggs and fruit served whole do not get one either.
- **House-made things** (sauce, dressing, stock, dough, syrup) are their own dish without a menu price: what goes into a batch, and how much the batch makes. Then a plate uses 2 oz of it.
- **The forgotten ones:** oil in the pan, butter to finish, bread on the table, lemon, the cup and the lid. Ask once, in one question, if none of them are mentioned.

## 2. Prices

From the kitchen book if there is one, otherwise from invoices or what the owner says. A missing price stays missing. Never use a usual or average price: it makes a number that looks right and is not. For the same reason no weight from memory for "one onion": ask, or let them weigh five.

## 3. Work it out

Before you calculate, read `references/units-and-packs.md` (units, pack sizes, the sums) and `references/kitchen-book.md` (the file the owner keeps). Calculate with a small program that you write and run, never in your head.

For each dish:

1. Cost of each ingredient: amount → into the unit it is bought in → ÷ usable → × price per unit. House-made things: cost of the batch ÷ what it makes, × the amount on the plate.
2. The sum, the food cost percent, and what is left in dollars. × sold a week, if they told you how many.
3. The price it needs: cost ÷ the owner's own target. Without a target take 30 percent, and say that it is only a yardstick.
4. The most expensive ingredient: its share of the cost, and what one ounce (or slice, or piece) more or less costs per plate and in a week.
5. An ingredient without a price: no total for this dish. Give what is known as "at least" and ask for the rest.

**A check that finds real mistakes:** plates sold a week × amount from the shelf, against what the invoice delivered. If 48 steaks need 44 lb and the invoice shows 31, ask where the rest comes from.

Then write all of it into `kitchen_book.xlsx` (a new one if there is none): every dish, every ingredient, every price with its date. Ingredients without a price go in too, with `?`, so that they can be counted later. If the prices came from an invoice, put its lines into Deliveries as well.

**Finish everything in one last run:** check the sums, save the files, open them again, and let the program print every number the answer needs.

## 4. Answer

1. When the numbers are checked and the files are saved, open `references/the-answer.md`.
2. Write the answer the way it says into the file `plate_answer.md`, beside the kitchen book. Read it once with the eyes of a tired owner, and correct what is unclear or too long.
3. Send exactly that text as your message, from the first line to the last. The file is there so that they find it again tomorrow.
