"""Opening count + bought - closing count = used. Compare that with what the sold plates should have used."""
import datetime as dt
import os
import xlsxwriter
from kitchen import Need, Sheets, convert, day, nice, read_input


def main():
    data, out, k = read_input(["to", "closing"])
    c, a, b, ask, note = k.cur, day(data.get("from")), day(data["to"]), [], []

    def amounts(rows, what):
        t = {}
        for x in rows or []:
            i = k.known(x["item"], x["unit"])
            if not i: ask.append(f"{x['item']}: made in house, count what is in it instead"); continue
            try: t[x["item"]] = t.get(x["item"], 0) + convert(float(x["amount"]), x["unit"], i["unit"], i, x["item"])
            except Need as e: ask.append(str(e))
        return t
    closing, waste = amounts(data["closing"], "counted"), amounts(data.get("waste"), "thrown away")
    if data.get("opening"): opening = amounts(data["opening"], "counted")
    else:
        days = sorted({x["date"] for x in k.counts if x["date"] and (x["date"] < b)}); last = days[-1] if days else None
        opening = amounts([x for x in k.counts if x["date"] == last], "counted") if last else {}
        if last: note.append(f"Opening count taken from the book, {nice(last)}."); a = a or last + dt.timedelta(days=1)
        else: ask.append("There is no opening count. This count is saved, and next week the missing part can be worked out.")
    if data.get("bought") is not None: bought = amounts(data["bought"], "bought")
    else:
        bought = {}
        for x in k.deliveries:
            if x["date"] and x["date"] <= b and (not a or x["date"] >= a) and x["item"] in k.items: bought[x["item"]] = bought.get(x["item"], 0) + convert(x["packs"] * x["size"], x["unit"], k.items[x["item"]]["unit"], k.items[x["item"]], x["item"])
        note.append(f"Bought: from the deliveries in the book, {nice(a)} to {nice(b)}.")
    should, by = {}, {}
    for s in data.get("sold") or []:
        if s["dish"] not in k.dishes: ask.append(f"{s['dish']}: {s['count']} sold, but its recipe is not in the book. What went into it shows up as missing."); continue
        try:
            for n, x in k.uses(s["dish"]).items(): should[n] = should.get(n, 0) + x * float(s["count"]); by.setdefault(n, []).append(s["dish"])
        except Need as e: ask.append(str(e))
        k.dishes[s["dish"]]["sold_week"] = s["count"] if a and 6 <= (b - a).days + 1 <= 8 else k.dishes[s["dish"]].get("sold_week")
    rows, blind = [], []
    for n in closing:
        if n not in opening: note.append(f"{n}: no opening count, left out."); continue
        used = opening[n] + bought.get(n, 0) - closing[n]
        try: p = k.per_unit(n)
        except Need as e: ask.append(str(e)); p = 0.0
        if n not in should: blind.append((n, used, p)); continue
        miss = used - should[n] - waste.get(n, 0); rows.append((n, opening[n], bought.get(n, 0), closing[n], used, should[n], waste.get(n, 0), miss, p))
    rows.sort(key=lambda r: -r[7] * r[8]); lost = sum(r[7] * r[8] for r in rows if r[7] > 0)
    w = xlsxwriter.Workbook(os.path.join(out, "Weekly_count.xlsx")); S = Sheets(w, c)
    s = S.sheet("Missing", f"{k.name}: what went missing, {nice(a)} to {nice(b)}", "Used = opening + bought - closing. Missing = used - what the sold plates needed - what was written down as waste.",
                ["Item", "Unit", "Opening", "Bought", "Closing", "Used", "Plates needed", "Written down as waste", "Missing", "Price per unit", "Missing in money"], [30, 7, 10, 10, 10, 10, 11, 12, 10, 11, 13])
    for i, (n, o, bo, cl, us, sh, wa, mi, p) in enumerate(rows):
        r = 5 + i
        S.row(s, 4 + i, [n, k.items[n]["unit"], ("#in", o), ("#in", bo), ("#in", cl), ("#=", f"=C{r}+D{r}-E{r}", us), ("#", round(sh, 3)), ("#in", wa), ("#=", f"=F{r}-G{r}-H{r}", us - round(sh, 3) - wa), ("$$$", p), ("$=", f"=I{r}*J{r}", (us - round(sh, 3) - wa) * p)], bad=mi * p > 10 and mi > .05 * sh)
    e = 4 + len(rows)
    if rows: S.row(s, e, ["Went missing, together", "", "", "", "", "", "", "", "", "", ("$=", f'=SUMIF(K5:K{e},">0")', sum(max(0, (r[4] - round(r[5], 3) - r[6]) * r[8]) for r in rows))], bold=True)
    for j, (n, us, p) in enumerate(blind): S.row(s, e + 3 + j, [f"No recipe uses it: {n}", k.items[n]["unit"], "", "", "", us, "", "", "", ("$$$", p), ""])
    w.close(); print("made:", os.path.join(out, "Weekly_count.xlsx"))
    print(f"\n== {k.name}, {nice(a)} to {nice(b)}")
    for x in note: print("NOTE:", x)
    for n, o, bo, cl, us, sh, wa, mi, p in rows:
        u = k.items[n]["unit"]; word = "NO PRICE" if not p else "MISSING" if mi * p > 5 and mi > .03 * sh else ("MORE THAN POSSIBLE" if mi < 0 and -mi > .05 * sh else "fine")
        print(f"{word}: {n}: used {us:,.2f} {u}, plates needed {sh:,.2f}, waste {wa:,.2f}, difference {mi:+,.2f} {u} = {c}{mi * p:+,.2f} ({mi / sh:+.1%}). In: {', '.join(sorted(set(by[n])))}")
    print(f"WENT MISSING TOGETHER: {c}{lost:,.2f}")
    if data.get("food_sales"):
        allu = sum(r[4] * r[8] for r in rows) + sum(x[1] * x[2] for x in blind); fs = float(data["food_sales"])
        print(f"FOOD COST of what was counted: {c}{allu:,.2f} of {c}{fs:,.2f} food sales = {allu / fs:.1%}. Without the missing part {(allu - lost) / fs:.1%}")
    for n, us, p in blind: print(f"NO RECIPE uses {n}: {us:,.2f} {k.items[n]['unit']} gone, {c}{us * p:,.2f}. Nobody can say if that is right")
    for n in should:
        if n not in closing: print(f"NOT COUNTED: {n}, the plates needed {should[n]:,.2f} {k.items[n]['unit']}")
    for x in dict.fromkeys(ask): print("ASK:", x)
    k.counts = [x for x in k.counts if x["date"] != b] + [dict(date=b, item=n, amount=round(v, 4), unit=k.items[n]["unit"]) for n, v in closing.items()]
    start = a - dt.timedelta(days=1) if a else None  # the opening count was taken the evening before
    if data.get("opening") and start and not any(x["date"] == start for x in k.counts): k.counts += [dict(date=start, item=n, amount=round(v, 4), unit=k.items[n]["unit"]) for n, v in opening.items()]
    k.save(out)


main()
