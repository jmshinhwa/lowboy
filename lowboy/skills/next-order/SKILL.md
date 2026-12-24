---
name: next-order
description: Turns what is on the shelf and the plates a restaurant or cafe expects to sell into a supplier order in whole cases, one list for each supplier with a text ready to send. Uses the recipes, pack sizes and last prices in the kitchen book. Use when someone running a kitchen asks what to order for the weekend, tomorrow or a party, shares a shelf count before ordering, or wants the order text for a food supplier. For shops that resell finished products by SKU, a stock planner fits better.
---

# Next order

Orders get written at the walk-in door with a phone in one hand, from memory. That is how there are two cases of cream on Monday and no potatoes on Saturday.

## 1. Collect

- **What is there**: tonight's count, a photo of the shelf sheet, or the last count in the kitchen book. If it is older than two days, ask for the five items that run out first instead of a full count.
- **What is expected**: plates per dish for the days until the next delivery. From the owner, from last week's sales, from bookings. If they only say "a normal weekend", take the numbers sold last week from the book, split them by the days, and show them so that they can correct them.
- **What is on its way**, and what they want to have in any case ("Keep on hand" in the book).
- **A little extra**: 10 percent unless they say otherwise. Fish and herbs less.

## 2. Let the script calculate

`order.json`:

```json
{"kitchen": "Larkspur Bistro", "for": "Friday to Sunday", "counted_on": "2026-12-24", "extra_pct": 10,
 "on_hand": [{"item": "Lamb shoulder", "amount": 11, "unit": "lb"}],
 "expect": [{"dish": "Lamb plate", "count": 30}],
 "coming": [], "also": [{"item": "Olive oil", "packs": 1}]}
```

```
python3 ${CLAUDE_SKILL_DIR}/scripts/order.py order.json <output folder> [kitchen_book.xlsx]
```

(`scripts/order.py` in this skill's folder.) It needs the kitchen book with recipes and pack sizes. It rounds up to whole packs and prints what will be left over.

Look at the left-overs with your own head. If a whole case is opened for two pounds and the thing spoils, say it: a smaller pack, the shop around the corner, or one plate less on the menu may be better. The script does not know what spoils. You do.

## 3. Answer

The work is finished when this answer is written, not when the file is saved.

1. **The order in one line for each supplier**: what, how many, about how much.
2. The text for each supplier, ready to send: delivery day, then one line per item with number and pack, nothing else. If the owner told you the cut-off time, put it in.
3. What they do **not** need, because it is there. That is where the money is saved.
4. Anything that will be left over and does not keep.
5. Your questions: items that were not counted, dishes without a recipe.

You write the order. The owner sends it.
