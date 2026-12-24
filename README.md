# Lowboy

**Kitchen math after close, for small restaurants and cafes.** Works with Claude.

A lowboy is the fridge under the counter. This is the math under the food: four jobs an owner does at night, or doesn't get to.

> *"Butter: same $118.80, but the case is 30 lb, not 36. That's $3.30 → $3.96 a lb (+20%)."*
> From the first example. The invoice looked fine, and its sums were right.

![A creased supplier invoice and what Lowboy found on it](lowboy/images/01_invoice.jpg)

## What it does

| You have | You get | Skill |
|---|---|---|
| A photo or PDF of a supplier invoice | What got dearer since last time, packs that got smaller, wrong lines, what each rise costs per plate, and the note to your rep with the credit in it | `delivery-check` |
| Recipe notes and prices | What a dish really costs with trim and house-made sauces, what is left in dollars, what one ounce more or less is worth in a week | `plate-cost` |
| Your count sheet and sales by dish | What is missing, in pounds and dollars, and the quickest way to find out why | `weekly-count` |
| What is on the shelf and the plates you expect | The order in whole cases, one text for each supplier, and what you do not need to buy | `next-order` |

All four share one Excel file, **`kitchen_book.xlsx`**. It holds your prices, plates, deliveries and counts, with working formulas. You keep it. Attach it the next time and Lowboy remembers.

## Try it

In Claude Code: `/plugin install lowboy --marketplace jmshinhwa/lowboy`. In the Claude app: Plugins, Add, Upload plugin, with the folder [`lowboy`](lowboy) as a zip.

Add the plugin, attach your own file, and write the way you talk:

1. *"Last two deliveries from my supplier. Something is off."* (attach two invoices from the same supplier)
2. *"What does this dish actually cost me? I charge 36."* (attach your recipe note and an invoice)
3. *"Did the count. Left is last Sunday, right is today. Where is my money going?"* (attach the count sheet, the sales by dish, and `kitchen_book.xlsx`)
4. *"What do I order for Friday to Sunday?"* (attach `kitchen_book.xlsx` and say what is on the shelf)

Start with number 1. It needs nothing but two invoices.

The folder [`examples`](examples) on GitHub holds two made-up kitchens, a bistro and a breakfast cafe: the creased invoice, the notebook page, the count sheet, what was asked, and the whole answer. Only folder paths were taken out of the answers.

## What it will not do

- **It does not guess.** No price, no weight of "one onion", no usual food cost. If something is missing it asks, and a dish with a missing price gets no total.
- It does not send anything, order anything or pay anything. You get the text. You send it.
- It does not tell you that somebody is stealing. It tells you what is gone.
- It is no bookkeeping and no tax advice.

## Good to know

- Pack sizes like `36/1 LB`, `15 DZ`, `4/1 GAL` and meat billed by weight are understood. Ounces, pounds, quarts, grams, pieces and slices are converted. From pieces to weight it asks you once and writes it in the book.
- US dollars by default. Say another currency and it uses that.
- Photos: flat, with light from the side. It reads creased and crooked paper, but not what is not there.
- **How it calculates:** Lowboy is a set of written instructions, no program. Claude writes a small calculation for your numbers and runs it, so "Code execution and file creation" has to be on in your Claude settings (it is by default, says Claude's help page).
- **If a number looks wrong**, say *"show me how you got that"* and you see the sum behind it. If it is still wrong, write to support@getreadystack.com with the line from the invoice. Black out the names.

## Data

Lowboy has no server, no account and no connector. It sends nothing to us or to anybody else. Your invoices stay in your conversation with Claude and in the file you keep. See [PRIVACY.md](lowboy/PRIVACY.md).

## Who made it

Rulestamp. Support: support@getreadystack.com. Not made by or connected with Anthropic. "Claude" is named only to say what it works with. Written with the help of AI and tested on the made-up kitchens in the examples. MIT license.

## In this repository

- [`lowboy`](lowboy): the plugin, written instructions only
- [`examples`](examples): two made-up kitchens, ten jobs, with the files that came out
- [`tools`](tools): the same sums as small Python programs. The plugin does not use them, we check it with them
