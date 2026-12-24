"""Cost one or more dishes from the prices in the kitchen book, with trim, house-made batches and unit conversion."""
import math
from kitchen import Need, day, read_input, unit


def main():
    data, out, k = read_input(["dishes"])
    c, ask, target = k.cur, [], float(data.get("target_pct") or 30) / 100
    for p in data.get("prices") or []:
        old = k.items.get(p["item"]) or {}
        if p.get("price") and p.get("size"):
            k.items[p["item"]] = dict(supplier=p.get("supplier") or old.get("supplier") or "", unit=unit(p["unit"]), size=float(p["size"]), price=float(p["price"]), date=day(p.get("date")) or old.get("date"), before=old.get("before"), before_date=old.get("before_date"),
                                      par=p.get("par") or old.get("par"), one_is={**(old.get("one_is") or {}), **(p.get("one_is") or {})}, also=old.get("also") or "")
        elif old: old["one_is"] = {**(old.get("one_is") or {}), **(p.get("one_is") or {})}; old["par"] = p.get("par") or old.get("par")
        else: k.known(p["item"], p.get("unit") or "each")["one_is"] = p.get("one_is") or {}
    for d in data["dishes"]:
        k.dishes[d["name"]] = dict(price=d.get("price"), sold_week=d.get("sold_week") or (k.dishes.get(d["name"]) or {}).get("sold_week"), makes=d.get("makes") or "",
                                   parts=[dict(item=p["item"], amount=float(p["amount"]), unit=unit(p["unit"]), usable=float(p["usable"]) if p.get("usable") else 1.0) for p in d["parts"]])
        for p in d["parts"]:
            if p["item"] not in [x["name"] for x in data["dishes"]]: k.known(p["item"], p["unit"])
            if p.get("ask"): ask.append(f"{d['name']}, {p['item']}: {p['ask']}" + ("" if p.get("usable") else ". Counted as 100% usable, so the plate costs at least this much"))
    board = []
    for d in data["dishes"]:
        name, pr = d["name"], d.get("price"); print(f"\n== {name}" + (f", on the menu for {c}{pr:,.2f}" if pr else ", made in house"))
        total, rows, holes = 0.0, [], 0
        for p in k.dishes[name]["parts"]:
            try: x = k.part_cost(p)
            except Need as e: ask.append(f"{name}: {e}"); holes += 1; print(f"  {p['item']}: ? {e}"); continue
            total += x; rows.append((x, p))
        for x, p in sorted(rows, key=lambda r: -r[0]): print(f"  {c}{x:7.3f}  {p['item']}, {p['amount']:g} {p['unit']}" + (f", {p['usable']:.0%} usable" if p["usable"] < 1 else ""))
        if holes: print(f"  NOT FINISHED: {holes} ingredients have no cost. The total would be too low, so there is none."); continue
        if not pr:
            print(f"  one batch {c}{total:,.2f}" + (f", makes {d['makes']}" if d.get("makes") else "")); continue
        need = total / target; nice_price = math.ceil(need * 2) / 2
        print(f"  COST {c}{total:,.2f} | FOOD COST {total / pr:.1%} | LEFT AFTER FOOD {c}{pr - total:,.2f}")
        print(f"  for a food cost of {target:.0%} it needs {c}{need:,.2f}" + (f" (say {c}{nice_price:,.2f})" if need > pr else ", so the price is fine"))
        x, p = max(rows, key=lambda r: r[0]); one = x / p["amount"]
        s = k.dishes[name].get("sold_week")
        print(f"  most of it: {p['item']}, {x / total:.0%} of the plate. One {p['unit']} more or less is {c}{one:,.2f}" + (f", {c}{one * s:,.2f} a week at {s:g} plates" if s else ""))
        board.append((name, pr - total, total / pr, s))
    if len(board) > 1:
        print("\n== Side by side, by what is left after food")
        for n, l, f, s in sorted(board, key=lambda x: -x[1]): print(f"  {c}{l:,.2f} a plate, food cost {f:.1%}, {n}" + (f", {s:g} a week = {c}{l * s:,.2f}" if s else ""))
    print()
    for a in ask: print("ASK:", a)
    k.save(out)


main()
