"""Expected plates x recipes - what is on the shelf = what to order, in whole packs, one list for each supplier."""
import datetime as dt
import math
import os
import xlsxwriter
from kitchen import Need, Sheets, convert, day, nice, read_input


def main():
    data, out, k = read_input(["for"])
    c, ask, extra = k.cur, [], 1 + float(data.get("extra_pct") or 0) / 100

    def amounts(rows):
        t = {}
        for x in rows or []:
            i = k.known(x["item"], x["unit"])
            if not i: continue
            try: t[x["item"]] = t.get(x["item"], 0) + convert(float(x["amount"]), x["unit"], i["unit"], i, x["item"])
            except Need as e: ask.append(str(e))
        return t
    if data.get("on_hand"): have = amounts(data["on_hand"])
    else:
        days = sorted({x["date"] for x in k.counts if x["date"]})
        have = amounts([x for x in k.counts if days and x["date"] == days[-1]])
        print(f"SHELF: taken from the count of {nice(days[-1])}. What was sold since then is not taken off." if days else "SHELF: there is no count. Everything looks empty.")
    coming, need, why = amounts(data.get("coming")), {}, {}
    for e in data.get("expect") or []:
        if e["dish"] not in k.dishes: ask.append(f"{e['dish']}: its recipe is not in the book, so nothing is ordered for it"); continue
        try:
            for n, x in k.uses(e["dish"]).items(): need[n] = need.get(n, 0) + x * float(e["count"]); why.setdefault(n, []).append(f"{e['count']:g} {e['dish']}")
        except Need as x: ask.append(str(x))
    lines, plenty = [], []
    for n, i in k.items.items():
        want = max(need.get(n, 0) * extra, float(i.get("par") or 0))
        if not want: continue
        if n not in have and n in need: ask.append(f"{n}: not counted. The plates need {need[n]:,.2f} {i['unit']}. Counted as an empty shelf")
        gap = want - have.get(n, 0) - coming.get(n, 0)
        if gap <= 1e-9: plenty.append((n, have.get(n, 0) + coming.get(n, 0), want)); continue
        if not i.get("size") or not i.get("price"): ask.append(f"{n}: short by {gap:,.2f} {i['unit']}, but pack size and price are not in the book. Not in the order below"); continue
        packs = math.ceil(round(gap / i["size"], 6)); lines.append((i.get("supplier") or "Supplier?", n, want, have.get(n, 0), coming.get(n, 0), gap, i["size"], packs, i["price"], i["unit"], packs * i["size"] - gap))
    for x in data.get("also") or []:
        i = k.items.get(x["item"])
        if not i or not i.get("size") or not i.get("price"): ask.append(f"{x['item']}: pack size and price are not in the book. Not in the order below")
        else: lines.append((i.get("supplier") or "Supplier?", x["item"], 0, have.get(x["item"], 0), 0, 0, i["size"], x["packs"], i["price"], i["unit"], 0))
    lines.sort(key=lambda x: (x[0], x[1])); total = sum(x[7] * x[8] for x in lines)
    w = xlsxwriter.Workbook(os.path.join(out, "Order_sheet.xlsx")); S = Sheets(w, c)
    s = S.sheet("Order", f"{k.name}: order for {data['for']}", f"Plates expected, {extra - 1:.0%} extra, minus what is on the shelf and on its way. Change the packs in blue.", ["Supplier", "Item", "Needed", "On the shelf", "Coming", "Short", "Unit", "In one pack", "Packs to order", "Pack price", "Costs", "Left over"], [24, 30, 10, 11, 9, 10, 7, 10, 10, 11, 11, 10])
    for n, (su, it, wa, ha, co, ga, si, pa, pr, u, le) in enumerate(lines):
        r = 5 + n
        S.row(s, 4 + n, [su, it, ("#", wa), ("#in", ha), ("#in", co), ("#=", f"=MAX(0,C{r}-D{r}-E{r})", max(0, wa - ha - co)), u, ("#", si), ("#in", pa), ("$", pr), ("$=", f"=I{r}*J{r}", pa * pr), ("#=", f"=I{r}*H{r}-F{r}", pa * si - max(0, wa - ha - co))])
    if lines: S.row(s, 4 + len(lines), ["Together", "", "", "", "", "", "", "", "", "", ("$=", f"=SUM(K5:K{4 + len(lines)})", total), ""], bold=True)
    w.close(); print("made:", os.path.join(out, "Order_sheet.xlsx"))
    for su in dict.fromkeys(x[0] for x in lines):
        L = [x for x in lines if x[0] == su]; print(f"\n== {su}, about {c}{sum(x[7] * x[8] for x in L):,.2f}")
        for x in L: print(f"  {x[7]:g} x {x[1]} ({x[6]:g} {x[9]})" + (f"   [needs {x[2]:,.2f}, has {x[3]:,.2f}" + (f", {x[4]:,.2f} coming" if x[4] else "") + f", {x[10]:,.2f} {x[9]} left over]" if x[2] else "   [you asked for it]"))
    print(f"\nTOTAL about {c}{total:,.2f} at the last prices in the book")
    print("ENOUGH THERE: " + (", ".join(f"{n} ({a:,.1f} {k.items[n]['unit']}, needs {b:,.1f})" for n, a, b in plenty) or "nothing"))
    for x in dict.fromkeys(ask): print("ASK:", x)
    if data.get("on_hand"):
        d = day(data.get("counted_on")) or dt.date.today()
        k.counts = [x for x in k.counts if x["date"] != d] + [dict(date=d, item=n, amount=round(v, 4), unit=k.items[n]["unit"]) for n, v in have.items()]
    k.save(out)


main()
