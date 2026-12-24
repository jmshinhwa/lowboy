"""Check supplier invoices line by line, compare every price with the kitchen book, and show what a rise does to each plate."""
import sys
from kitchen import Need, convert, day, nice, read_input, unit


def main():
    data, out, k = read_input(["invoices"])
    c, ask, risen, credit, bought = k.cur, [], {}, [], {}
    for inv in sorted(data["invoices"], key=lambda x: str(x.get("date") or "")):
        d, who, num = day(inv.get("date")), inv.get("supplier") or "", str(inv.get("number") or "")
        print(f"\n== {who}, invoice {num or '?'}, {nice(d)}")
        if num and any(x["invoice"] == num and x["supplier"] == who for x in k.deliveries):
            print("ALREADY IN THE BOOK: this invoice was read before. Not counted again. Is it being paid twice?"); continue
        paper, here = 0.0, {}
        for l in inv["lines"]:
            name, u, packs = l["item"], unit(l.get("unit")), float(l.get("packs") or 1)
            total = float(l["line_total"])
            paper += total
            if l.get("per_unit") is not None and l.get("weight"):
                right, size = float(l["weight"]) * float(l["per_unit"]), float(l["weight"]) / packs; price = size * float(l["per_unit"])
            elif l.get("price") is not None and l.get("size"):
                price, size = float(l["price"]), float(l["size"]); right = packs * price
            else:
                ask.append(f"{name}: pack size or price cannot be read"); continue
            off = round(total - right, 2)
            if abs(off) >= .02:
                print(f"LINE IS WRONG: {name}: {packs:g} x {c}{price:,.2f} is {c}{right:,.2f}, the paper says {c}{total:,.2f}. Off by {c}{abs(off):,.2f}")
                if off > 0: credit.append((name, off, "charged too much on the line"))
            got = float(l["received"]) if l.get("received") is not None else packs
            if got < packs:
                credit.append((name, (packs - got) * price, f"{packs - got:g} of {packs:g} did not come")); print(f"SHORT: {name}: {got:g} of {packs:g} came")
            old = k.items.get(name)
            if old and not old.get("price"): old["unit"] = u  # first real price: from now on in the unit it is bought in
            if old and old["unit"] != u:
                try: size = convert(size, u, old["unit"], old, name); u = old["unit"]
                except Need as e: ask.append(str(e)); continue
            now = price / size
            k.deliveries.append(dict(date=d, supplier=who, invoice=num, item=name, packs=got, size=round(size, 4), unit=u, price=round(price, 4)))
            here[name] = here.get(name, 0) + got * size; bought[name] = here[name]  # only the newest delivery counts for 'extra on this delivery'
            if old and old.get("price") and old.get("size") and old.get("date") and d and old["date"] > d:
                print(f"  {name}: older than the price in the book, kept as history"); continue
            if old and old.get("price") and old.get("size"):
                was = old["price"] / old["size"]; smaller = size < old["size"] * .995 and not l.get("weight")
                if abs(now / was - 1) > .003:
                    risen[name] = (risen[name][0] if name in risen else was, now, old["size"], size, old["price"], price, smaller, old.get("date"))
                old.update(before=round(was, 6), before_date=old.get("date"), supplier=who or old.get("supplier"), size=round(size, 4), price=round(price, 4), date=d, also=l.get("on_paper") or old.get("also") or "")
            else:
                k.items[name] = dict(old or {}, supplier=who, unit=u, size=round(size, 4), price=round(price, 4), date=d, before=None, before_date=None, par=(old or {}).get("par"), one_is=l.get("one_is") or (old or {}).get("one_is") or {}, also=l.get("on_paper") or "")
                print(f"  new in the book: {name}, {c}{now:,.3f} per {u}")
            if l.get("one_is"): k.items[name]["one_is"] = {**(k.items[name].get("one_is") or {}), **l["one_is"]}
            if l.get("unsure"): ask.append(f"{name}: {l['unsure']}")
        fees = sum(float(x["amount"]) for x in inv.get("fees") or []) + float(inv.get("tax") or 0)
        earlier = [x for x in k.deliveries if x["supplier"] == who and x["invoice"] != num]
        for x in inv.get("fees") or []:
            last = [y for y in earlier if y["item"] == "Fee: " + x["what"]]
            print(f"FEE: {x['what']} {c}{float(x['amount']):,.2f}" + (f", last time {c}{last[-1]['price']:,.2f}" if last else ", NEW: it was not on the earlier invoices in the book" if earlier else ""))
            k.deliveries.append(dict(date=d, supplier=who, invoice=num, item="Fee: " + x["what"], packs=1, size=1, unit="each", price=float(x["amount"])))
        if inv.get("printed_total") is not None:
            off = round(float(inv["printed_total"]) - paper - fees, 2)
            print(f"TOTAL {'adds up' if abs(off) < .02 else 'DOES NOT ADD UP'}: lines {c}{paper:,.2f} + fees and tax {c}{fees:,.2f} = {c}{paper + fees:,.2f}, printed {c}{float(inv['printed_total']):,.2f}" + ("" if abs(off) < .02 else f", off by {c}{off:,.2f}. Look at the paper again before you tell anybody"))
    print("\n== What changed since last time")
    now = {n: r[1] for n, r in risen.items()}
    for n, (was, new, s0, s1, p0, p1, small, when) in sorted(risen.items(), key=lambda x: -(x[1][1] - x[1][0]) * bought.get(x[0], 0)):
        u = k.items[n]["unit"]; extra = (new - was) * bought.get(n, 0)
        print(f"{n}: {c}{was:,.3f} -> {c}{new:,.3f} per {u}, {new / was - 1:+.1%} since {nice(when)}. On this delivery {c}{extra:+,.2f}" + (f"  << SMALLER PACK: {s0:g} -> {s1:g} {u}, pack price {c}{p0:,.2f} -> {c}{p1:,.2f}" if small else ""))
    if not risen: print("Nothing changed, or there was no earlier price to compare with. From now on there is.")
    week, plates = 0.0, []
    for name, info in k.dishes.items():
        if not info.get("price"): continue
        try: a, b = k.cost(name, price={**{n: r[0] for n, r in risen.items()}}), k.cost(name)
        except Need as e: ask.append(f"{name}: {e}"); continue
        if abs(b - a) >= .005: plates.append((name, a, b, info.get("price"), info.get("sold_week"))); week += (b - a) * (info.get("sold_week") or 0)
    if plates:
        print("\n== What that does to a plate")
        for n, a, b, p, s in sorted(plates, key=lambda x: -(x[2] - x[1]) * (x[4] or 1)):
            print(f"{n}: {c}{a:,.2f} -> {c}{b:,.2f} ({c}{b - a:+,.2f} a plate), food cost {a / p:.1%} -> {b / p:.1%}" + (f", {s:g} sold a week = {c}{(b - a) * s:+,.2f} a week" if s else ""))
        if week: print(f"ALL PLATES TOGETHER: {c}{week:+,.2f} a week, {c}{week * 52:+,.2f} a year if nothing changes")
    elif risen: print("(No plates in the book use these yet. With plate-cost the next check also shows what a rise does to a plate.)")
    if credit:
        print(f"\n== Ask for a credit: {c}{sum(x[1] for x in credit):,.2f}")
        for n, a, why in credit: print(f"{n}: {c}{a:,.2f} ({why})")
    for a in ask: print("ASK:", a)
    k.save(out)


main()
