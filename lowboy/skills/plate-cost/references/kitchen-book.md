# The kitchen book: kitchen_book.xlsx

One Excel file that the owner keeps and brings back. Four skills share it, so its layout is fixed: same sheets, same columns, same order, every time. A book from last week has to fit next week.

## Reading it

- **Where it is:** among the files the owner attached, or in the project this chat belongs to. If it is not there, there is none yet. Make a new one and do not search the computer for it.
- Row 1 of a sheet is a title, row 2 a sentence, row 3 empty, **row 4 the column headings, row 5 the first entry**. Find columns by their heading, not by their letter, in case the owner moved something.
- **Read only what was typed in, and work out the rest again.** Do not trust the stored result of a formula: a phone or another program may have lost it. Price per unit is Pack price divided by In one pack.
- A `?` or an empty cell means nobody knows it yet, be it a price, an amount or a date. It is not zero. Write it the same way.
- Keep everything that is in the book. Add and change, never drop an item, a dish, a delivery or a count.

## The six sheets

Always write all six, in this order, also when one is still empty. "typed" is a plain value, "formula" is a formula. Dates are real dates, shown like Dec 17, 2026, never text.

**Plates**: Dish · Menu price · Food cost (formula) · Food cost % (formula) · Left after food (formula) · Sold a week · Left after food, a week (formula) · Makes · Cost of one unit (formula)
Dishes with a menu price first, then what is made in house (name followed by two spaces and "(made in house)", no menu price). If one ingredient has no price: Food cost says `price missing` and the formulas beside it stay empty.

**Prices**: Item · Supplier · Unit · In one pack · Pack price · Price per unit (formula) · From · Before, per unit · Before, date · Changed (formula) · Keep on hand · One is · Name on the invoice
One row for each thing that is bought, the latest price only. "From" is the date of that price. "Before, per unit" is a typed number with the date in the next column. "One is" holds weights the owner gave, like `each=4.2 oz`; several are separated by `; `. An item without a price still gets its row, with `?` for pack and price, so that it can be counted.

**Dishes**: Dish · Menu price · Sold a week · Makes · Ingredient · Amount · In · Usable · From the shelf (formula) · Unit · Cost (formula)
One row for each ingredient. Usable is 1 when nothing is trimmed, 0.82 for 82 percent. "Unit" is the unit the item is bought in (column Unit in Prices). Makes is like `1.5 qt`, only for things made in house. Here those things stand under their plain name, both as Dish and as Ingredient: "(made in house)" belongs only on the sheet Plates.

**Deliveries**: Date · Supplier · Invoice · Item · Packs · In one pack · Unit · Pack price · Together (formula)
One row for each line of each invoice, never deleted. Packs is what **came**, not what was billed. A fee is a row too: Item `Fee: Fuel surcharge`, Packs 1, In one pack 1, Unit `each`.

**Counts**: Date · Item · On hand · Unit
One row for each item of each count, with the day the count was taken.

**About**: What · Value
Four rows: Kitchen (its name), Currency (`$`), Written on (today), Items / dishes (`14 / 5`).

## The formulas

For row 5. In the third line 1.5 is the number from Makes. In the fifth line 0.0625 turns the recipe unit into the buying unit (here ounces into pounds); work it out for each row.

```
Plates    Food cost        =SUMIFS(Dishes!$K$5:$K$40,Dishes!$A$5:$A$40,"Ribeye frites")
Plates    Food cost %      =C5/B5      Left after food =B5-C5      Left a week =E5*F5
Plates    Cost of one unit =C5/1.5
Prices    Price per unit   =E5/D5      Changed =F5/H5-1
Dishes    From the shelf   =0.0625*F5/H5
Dishes    Cost             =I5*INDEX(Prices!$F$5:$F$60,MATCH(E5,Prices!$A$5:$A$60,0))
Dishes    Cost, if the ingredient is made in house   =I5*Plates!$I$9
Deliveries Together        =E5*H5
```

**Every formula cell must also carry its result**, or the owner sees empty cells in the phone preview. XlsxWriter takes the result together with the formula. With another library, let a spreadsheet program recalculate the file; if there is none, write the plain number instead of the formula.

## How it looks

Arial 10. Title 16 and bold. Headings white on dark blue (1F4E79). Numbers the owner may change in blue (1557C0). Rows to look at (a price up more than 2 percent, a dish with a missing price) in light red (FCE9E4). Money with two decimals, price per unit and cost of an ingredient with three, percent with one. Columns wide enough that nothing is cut off, headings stay in view when scrolling, landscape, one page wide.

## Before you hand it over

Open the saved file again and compare: every item, dish, delivery and count that was in the old book is still there · no cell shows an error · the food cost of each dish in the file is the number you say in your answer.
