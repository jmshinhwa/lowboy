---
name: plate-cost
description: Works out what a dish really costs a restaurant or cafe, from the recipe and the real supplier prices, including trim and bone, house-made sauces and unit conversion (ounces against a 36 lb case). Shows food cost percent, what is left after food in dollars, the menu price it needs, and what one ounce more or less does in a week. Use when someone running a kitchen asks what a dish or drink costs, what to charge, whether a menu price still works, or shares a recipe or portion notes with prices.
---

# Plate cost

Most owners price a dish by looking at the place across the street. The real cost sits in three spots nobody writes down: what is trimmed away, what is "just a little" of something expensive, and the sauce that was made on Tuesday. Get those three right and the number is right.

## 1. Collect the recipe

Take it from whatever there is: notes, a photo of the prep sheet, a sentence. One plate, not one batch. For each ingredient: amount, unit, and how much of it is usable.

- **Trim.** A 12 oz steak cut from a piece with fat and bone needs more than 12 oz from the shelf. If the owner knows it ("I get 82 percent"), use it. If not, leave `usable` out and add `"ask": "weigh one before and after trimming"`. The script then counts 100 percent, and you say that the plate costs **at least** this much. Do not put in a usual percentage, not even a careful one: it stays in the kitchen book, and three weeks later the count shows chickens that never existed.
- **Bought by the piece, served by the piece** has no trim: half a bird is 0.5 each, one egg is 1 each. Mussels, eggs and fruit served whole do not get one either.
- **House-made things** (sauce, dressing, stock, dough, syrup) are their own dish with `makes` and no menu price. Then a plate uses 2 oz of it.
- **The forgotten ones:** oil in the pan, butter to finish, bread on the table, lemon, the cup and the lid. Ask once, in one question, if none of them are mentioned.

## 2. Prices

From the kitchen book if there is one, otherwise from invoices or what the owner says. A missing price stays missing. Never use a usual or average price: it makes a number that looks right and is not. For the same reason no weight from memory for "one onion": ask, or let them weigh five.

## 3. Let the script calculate

`plates.json`:

```json
{"kitchen": "Larkspur Bistro", "target_pct": 30,
 "prices": [{"item": "Lamb shoulder", "supplier": "Harbor & Field", "price": 142.12, "size": 15.2, "unit": "lb", "date": "2026-12-17"},
            {"item": "Lemon", "price": 38.00, "size": 115, "unit": "each", "one_is": {"each": "4.2 oz"}}],
 "dishes": [
  {"name": "Mint yogurt", "makes": "2 qt", "parts": [{"item": "Yogurt", "amount": 1.75, "unit": "qt"}]},
  {"name": "Lamb plate", "price": 27, "sold_week": 40, "parts": [
    {"item": "Lamb shoulder", "amount": 9, "unit": "oz", "usable": 0.78},
    {"item": "Mint yogurt", "amount": 2, "unit": "floz"}]}]}
```

`one_is` is only for something bought in one kind of unit and used in another (bought by the piece, used by weight). Prices already in the kitchen book do not have to be repeated. `target_pct` is the owner's own goal; without one the script uses 30, and you say that it is only a yardstick.

```
python3 ${CLAUDE_SKILL_DIR}/scripts/plate.py plates.json <output folder> [kitchen_book.xlsx]
```

(`scripts/plate.py` in this skill's folder.) If it prints NOT FINISHED, there is no total for that dish, and you must not make one up.

## 4. Answer

The work is finished when this answer is written, not when the file is saved.

1. **The dish, its cost, and what is left in dollars.** One sentence.
2. What makes it expensive: the one ingredient, and what one ounce or slice of it is worth in a week.
3. The price it would need, and one other way to get there (portion, trim, side). The owner decides. A dish with a high percentage can still bring in the most money: look at the dollars that are left before you call anything bad.
4. Several dishes: a short table, sorted by dollars left after food.
5. Your questions: what to weigh once, prices that are missing.

Do not say that a price is "too high for the market". You do not know their street.
