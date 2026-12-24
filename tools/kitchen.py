"""The kitchen book: one Excel file that remembers prices, plates, deliveries and counts.

Every Lowboy skill reads this file, adds to it and writes it back. Formulas are stored together with
their results, so the numbers also show in a phone preview. Needs openpyxl and xlsxwriter.
"""
import datetime as dt
import json
import os
import re
import sys

try:
    import openpyxl
    import xlsxwriter
except ImportError:
    sys.exit("This needs two free Python packages. Run: python3 -m pip install openpyxl xlsxwriter")

WEIGHT = {"oz": 1.0, "lb": 16.0, "g": 1 / 28.349523125, "kg": 1000 / 28.349523125}
VOLUME = {"floz": 1.0, "tsp": 1 / 6, "tbsp": 0.5, "cup": 8.0, "pt": 16.0, "qt": 32.0, "gal": 128.0, "ml": 1 / 29.5735295625, "l": 1000 / 29.5735295625}
COUNT = {"each": 1.0, "doz": 12.0}
WORDS = {"ea": "each", "ct": "each", "pc": "each", "pcs": "each", "piece": "each", "pieces": "each", "dozen": "doz", "dz": "doz", "#": "lb", "lbs": "lb", "pound": "lb", "pounds": "lb", "ounce": "oz", "ounces": "oz",
         "fl oz": "floz", "fl. oz": "floz", "fluid ounce": "floz", "gallon": "gal", "gallons": "gal", "quart": "qt", "quarts": "qt", "pint": "pt", "pints": "pt", "cups": "cup", "liter": "l", "litre": "l", "gram": "g", "grams": "g", "gr": "g"}


def unit(u):
    u = str(u or "each").strip().lower()
    return WORDS.get(u, u)


def kind(u):
    for name, table in (("weight", WEIGHT), ("volume", VOLUME), ("count", COUNT)):
        if u in table:
            return name, table[u]
    return "own:" + u, 1.0  # slice, loaf, bunch ... only equal to itself


class Need(Exception):
    """Something only a person can answer. It is asked, never guessed."""


def convert(amount, frm, to, item=None, name=""):
    """Convert between units. Weight to volume or pieces works only when the book knows what one weighs."""
    frm, to = unit(frm), unit(to)
    (ka, fa), (kb, fb) = kind(frm), kind(to)
    if ka == kb:
        return amount * fa / fb
    per = {unit(k): v for k, v in ((item or {}).get("one_is") or {}).items()}  # {"each": "6 oz"} = one each is 6 oz
    for a, b, fwd in ((frm, to, True), (to, frm, False)):
        for u, v in per.items():
            if kind(u)[0] != kind(a)[0]:
                continue
            m = re.match(r"\s*([\d.]+)\s*(.+)", str(v))
            n, vu = float(m.group(1)), unit(m.group(2))
            if kind(vu)[0] != kind(b)[0]:
                continue
            one = n * kind(vu)[1] / kind(b)[1] * (kind(a)[1] / kind(u)[1])  # one a in b
            return amount * one if fwd else amount / one
    raise Need(f"{name or 'This item'}: how much is one {frm} in {to}? (for example \"one_is\": {{\"{frm}\": \"5 {to}\"}})")


def day(s):
    if isinstance(s, dt.datetime):
        return s.date()
    if isinstance(s, dt.date) or not s or str(s).strip() == "?":
        return s or None
    return dt.date.fromisoformat(str(s)[:10])


def nice(d):
    return f"{d:%b} {d.day}" if d else "no date"


def read_input(need, argv=None):
    argv = argv or sys.argv
    if len(argv) < 3:
        sys.exit(f"Use: python3 {os.path.basename(argv[0])} input.json output_folder [kitchen_book.xlsx]")
    try:
        data = json.load(open(argv[1], encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"The JSON has a typo in line {e.lineno}: {e.msg}. Fix it and run again.")
    gone = [k for k in need if not data.get(k)]
    if gone:
        sys.exit("Missing in the JSON: " + ", ".join(gone))
    os.makedirs(argv[2], exist_ok=True)
    book = Kitchen(argv[3] if len(argv) > 3 else None)
    book.name = data.get("kitchen") or book.name
    book.cur = data.get("currency") or book.cur
    return data, argv[2], book


class Kitchen:
    """items: name -> dict(supplier, unit, size, price, date, before, before_date, par, one_is, also)
    dishes: name -> dict(price, sold_week, makes, parts=[dict(item, amount, unit, usable)])"""

    def __init__(self, path=None):
        self.name, self.cur, self.items, self.dishes, self.deliveries, self.counts = "", "$", {}, {}, [], []
        if path:
            self.load(path)

    # ---------- reading ----------
    def load(self, path):
        wb = openpyxl.load_workbook(path, data_only=True)

        def rows(sheet, key):
            if sheet not in wb.sheetnames:
                return []
            grid = list(wb[sheet].iter_rows(values_only=True))
            at = next((i for i, r in enumerate(grid) if key in r), None)
            if at is None:
                return []
            return [dict(zip(grid[at], r)) for r in grid[at + 1:] if r[grid[at].index(key)] not in (None, "")]

        for r in rows("About", "What"):
            if r["What"] == "Kitchen": self.name = r.get("Value") or ""
            if r["What"] == "Currency": self.cur = r.get("Value") or "$"
        def num(x):
            return x if isinstance(x, (int, float)) else None  # a "?" stays open

        for r in rows("Prices", "Item"):
            one = dict(x.split("=", 1) for x in str(r.get("One is") or "").split(";") if "=" in x)
            self.items[r["Item"]] = dict(supplier=r.get("Supplier") or "", unit=unit(r.get("Unit")), size=num(r.get("In one pack")), price=num(r.get("Pack price")), date=day(r.get("From")), before=num(r.get("Before, per unit")),
                                         before_date=day(r.get("Before, date")), par=r.get("Keep on hand"), one_is={k.strip(): v.strip() for k, v in one.items()}, also=r.get("Name on the invoice") or "")
        for r in rows("Dishes", "Dish"):
            d = self.dishes.setdefault(r["Dish"], dict(price=r.get("Menu price"), sold_week=r.get("Sold a week"), makes=r.get("Makes") or "", parts=[]))
            if r.get("Ingredient"):
                d["parts"].append(dict(item=r["Ingredient"], amount=r["Amount"], unit=unit(r["In"]), usable=r.get("Usable") if r.get("Usable") else 1))
        self.deliveries = [dict(date=day(r["Date"]), supplier=r["Supplier"], invoice=str(r.get("Invoice") or ""), item=r["Item"], packs=r["Packs"], size=r["In one pack"], unit=unit(r["Unit"]), price=r["Pack price"]) for r in rows("Deliveries", "Item")]
        self.counts = [dict(date=day(r["Date"]), item=r["Item"], amount=r["On hand"], unit=unit(r["Unit"])) for r in rows("Counts", "Item")]

    def known(self, name, u):
        """An item may be in the book before anybody knows its price. It can be counted and used, only not costed."""
        if name not in self.items and name not in self.dishes:
            self.items[name] = dict(supplier="", unit=unit(u), size=None, price=None, date=None, before=None, before_date=None, par=None, one_is={}, also="")
        return self.items.get(name)

    # ---------- arithmetic ----------
    def per_unit(self, name):
        i = self.items.get(name)
        if not i or not i.get("price") or not i.get("size"):
            raise Need(f"{name}: no price yet. What does one pack cost and how much is in it?")
        return i["price"] / i["size"]

    def part_cost(self, p, seen=(), price=None):
        """Cost of one ingredient in a dish. price: optional {item: price per unit} to look at other prices."""
        name, usable = p["item"], float(p.get("usable") or 1)
        if name in self.dishes and name not in self.items:  # a sauce or batch made in house
            if name in seen: raise Need(f"{name} is made from itself. Please check the recipe.")
            m = re.match(r"\s*([\d.]+)\s*(.+)", str(self.dishes[name].get("makes") or ""))
            if not m: raise Need(f"{name}: how much does one batch make?")
            return self.cost(name, seen + (name,), price) / float(m.group(1)) * convert(p["amount"], p["unit"], m.group(2), None, name) / usable
        i = self.items.get(name)
        if not i: raise Need(f"{name}: no price yet. What does one pack cost and how much is in it?")
        each = price[name] if price and name in price else self.per_unit(name)
        return convert(p["amount"], p["unit"], i["unit"], i, name) / usable * each

    def cost(self, dish, seen=(), price=None):
        return sum(self.part_cost(p, seen, price) for p in self.dishes[dish]["parts"])

    def uses(self, dish, seen=()):
        """What one plate takes from the shelf, before trimming: {item: amount in the item's unit}."""
        out = {}
        for p in self.dishes[dish]["parts"]:
            name, usable = p["item"], float(p.get("usable") or 1)
            if name in self.dishes and name not in self.items:
                m = re.match(r"\s*([\d.]+)\s*(.+)", str(self.dishes[name].get("makes") or ""))
                if not m or name in seen: raise Need(f"{name}: how much does one batch make?")
                share = convert(p["amount"], p["unit"], m.group(2), None, name) / float(m.group(1)) / usable
                for k, v in self.uses(name, seen + (name,)).items(): out[k] = out.get(k, 0) + v * share
            else:
                i = self.items.get(name)
                if not i: raise Need(f"{name}: it is in {dish} but not in the price list.")
                out[name] = out.get(name, 0) + convert(p["amount"], p["unit"], i["unit"], i, name) / usable
        return out

    # ---------- writing ----------
    def save(self, folder):
        path = os.path.join(folder, "kitchen_book.xlsx")
        w = xlsxwriter.Workbook(path)
        b = Sheets(w, self.cur)
        plates = [d for d in self.dishes if self.dishes[d].get("price")]
        batches = [d for d in self.dishes if not self.dishes[d].get("price")]
        nd, ni = max(1, sum(len(d["parts"]) for d in self.dishes.values())), max(1, len(self.items))
        # Plates
        s = b.sheet("Plates", f"{self.name}: what each plate costs", "Prices come from the sheet Prices, portions from the sheet Dishes. Change them there and this page follows.",
                    ["Dish", "Menu price", "Food cost", "Food cost %", "Left after food", "Sold a week", "Left after food, a week", "Makes", "Cost of one unit"], [34, 12, 12, 12, 14, 11, 15, 12, 13])
        for n, d in enumerate(plates + batches):
            r, info = 5 + n, self.dishes[d]
            try: c = self.cost(d)
            except Need: c = None
            pr, sold = info.get("price"), info.get("sold_week")
            m = re.match(r"\s*([\d.]+)", str(info.get("makes") or ""))
            b.row(s, 4 + n, [d + ("" if pr else "  (made in house)"), ("$", pr) if pr else "", ("$=", f'=SUMIFS(Dishes!$K$5:$K${4 + nd},Dishes!$A$5:$A${4 + nd},"{d.replace(chr(34), "")}")', c) if c is not None else "price missing",
                             ("%=", f"=C{r}/B{r}", c / pr) if c is not None and pr else "", ("$=", f"=B{r}-C{r}", pr - c) if c is not None and pr else "", sold if sold else "",
                             ("$=", f"=E{r}*F{r}", (pr - c) * sold) if c is not None and pr and sold else "", info.get("makes") or "", ("$$$=", f"=C{r}/{m.group(1)}", c / float(m.group(1))) if m and c is not None else ""], bad=c is None)
        # Prices
        s = b.sheet("Prices", "Prices", "The latest price of everything you buy. A blue number is yours to change.",
                    ["Item", "Supplier", "Unit", "In one pack", "Pack price", "Price per unit", "From", "Before, per unit", "Before, date", "Changed", "Keep on hand", "One is", "Name on the invoice"], [28, 24, 7, 10, 11, 11, 12, 11, 12, 10, 10, 18, 34])
        for n, (name, i) in enumerate(sorted(self.items.items(), key=lambda x: (x[1].get("supplier") or "~", x[0]))):
            r = 5 + n; now = i["price"] / i["size"] if i.get("price") and i.get("size") else None
            ch = now / i["before"] - 1 if now and i.get("before") else None
            b.row(s, 4 + n, [name, i.get("supplier") or "", i["unit"], ("#in", i.get("size")) if i.get("size") else "?", ("$in", i.get("price")) if i.get("price") else "?", ("$$$=", f"=E{r}/D{r}", now) if now else "", i.get("date") or "", ("$$$", i["before"]) if i.get("before") else "",
                             i.get("before_date") or "", ("%=", f"=F{r}/H{r}-1", ch) if ch is not None else "", ("#in", i["par"]) if i.get("par") else "", "; ".join(f"{k}={v}" for k, v in (i.get("one_is") or {}).items()), i.get("also") or ""], bad=bool(ch and ch > .02))
        # Dishes
        s = b.sheet("Dishes", "Dishes", "One row for each ingredient. 'Usable' is what is left after trimming, peeling and boning.",
                    ["Dish", "Menu price", "Sold a week", "Makes", "Ingredient", "Amount", "In", "Usable", "From the shelf", "Unit", "Cost"], [30, 11, 11, 11, 28, 9, 8, 9, 13, 8, 11])
        n = 0
        names = plates + batches
        for d in names:
            for p in self.dishes[d]["parts"]:
                r = 5 + n; house = p["item"] in self.dishes and p["item"] not in self.items
                try:
                    if house:
                        m = re.match(r"\s*([\d.]+)\s*(.+)", str(self.dishes[p["item"]].get("makes") or "")); u = unit(m.group(2)) if m else "?"
                        shelf = convert(p["amount"], p["unit"], u, None, p["item"]) if m else None
                        look = f"Plates!$I${5 + names.index(p['item'])}"
                    else:
                        i = self.items.get(p["item"]); u = i["unit"] if i else "?"
                        shelf = convert(p["amount"], p["unit"], u, i, p["item"]) if i else None
                        look = f"INDEX(Prices!$F$5:$F${4 + ni},MATCH(E{r},Prices!$A$5:$A${4 + ni},0))"
                    c = self.part_cost(p)
                except Need:
                    shelf = c = None; u = "?"
                b.row(s, 4 + n, [d, ("$in", self.dishes[d]["price"]) if self.dishes[d].get("price") else "", self.dishes[d].get("sold_week") or "", self.dishes[d].get("makes") or "", p["item"], ("#in", p["amount"]), p["unit"], ("%in", p.get("usable") or 1),
                                 ("#=", f"={shelf / p['amount']:.10g}*F{r}/H{r}", shelf / float(p.get("usable") or 1)) if shelf is not None and p["amount"] else "?", u, ("$$$=", f"=I{r}*{look}", c) if c is not None else "?"], bad=c is None)
                n += 1
        # Deliveries and counts
        s = b.sheet("Deliveries", "Deliveries", "Everything that came through the back door.", ["Date", "Supplier", "Invoice", "Item", "Packs", "In one pack", "Unit", "Pack price", "Together"], [12, 26, 12, 30, 8, 11, 8, 11, 12])
        for n, x in enumerate(sorted(self.deliveries, key=lambda x: (x["date"] or dt.date(2000, 1, 1), x["supplier"]))):
            b.row(s, 4 + n, [x["date"] or "?", x["supplier"], x["invoice"], x["item"], x["packs"], x["size"], x["unit"], ("$", x["price"]), ("$=", f"=E{5 + n}*H{5 + n}", x["packs"] * x["price"])])
        s = b.sheet("Counts", "Counts", "What was on the shelf when you counted.", ["Date", "Item", "On hand", "Unit"], [12, 32, 11, 9])
        for n, x in enumerate(sorted(self.counts, key=lambda x: (x["date"] or dt.date(2000, 1, 1), x["item"]))): b.row(s, 4 + n, [x["date"] or "?", x["item"], x["amount"], x["unit"]])
        s = b.sheet("About", "Your kitchen book", "Keep this file. Attach it the next time and Lowboy knows your prices, plates and counts.", ["What", "Value"], [22, 60])
        for n, x in enumerate([("Kitchen", self.name), ("Currency", self.cur), ("Written on", f"{dt.date.today():%B} {dt.date.today().day}, {dt.date.today().year}"), ("Items / dishes", f"{len(self.items)} / {len(plates)}")]): b.row(s, 4 + n, list(x))
        w.close()
        print("made:", path)
        return path


class Sheets:
    def __init__(self, w, cur="$"):
        self.w, self.cur, self.made = w, cur, {}
        self.nf = {"$": f'"{cur}"#,##0.00', "$$$": f'"{cur}"#,##0.000', "%": "0.0%", "#": "#,##0.##"}

    def f(self, **k):
        key = tuple(sorted(k.items()))
        if key not in self.made: self.made[key] = self.w.add_format({"font_name": "Arial", "font_size": 10, "font_color": "#1E2A32", "valign": "vcenter", **k})
        return self.made[key]

    def sheet(self, name, title, sub, heads, widths):
        s = self.w.add_worksheet(name); s.hide_gridlines(2); s.set_landscape(); s.fit_to_pages(1, 0); s.set_margins(.4, .4, .5, .5)
        for i, x in enumerate(widths): s.set_column(i, i, x)
        s.set_row(0, 26); s.write(0, 0, title, self.f(bold=True, font_size=16)); s.write(1, 0, sub, self.f(font_color="#5F6B73")); s.set_row(3, 30)
        for i, h in enumerate(heads): s.write(3, i, h, self.f(bold=True, font_color="#FFFFFF", bg_color="#1F4E79", text_wrap=True, indent=1 if i else 0))
        s.freeze_panes(4, 1); s.repeat_rows(3)
        return s

    def row(self, s, r, cells, bad=False, bold=False, lines=1):
        s.set_row(r, 15 * lines + 4)
        base = dict(bottom=1, bottom_color="#D3DBE1", bold=bold, **({"bg_color": "#FCE9E4"} if bad else {"bg_color": "#E8EFF5"} if bold else {}))
        for c, v in enumerate(cells):
            if isinstance(v, tuple) and v[1] is None: v = ""
            if isinstance(v, tuple):
                k = v[0]
                if k.endswith("="): s.write_formula(r, c, v[1], self.f(num_format=self.nf[k[:-1]], **base), v[2])
                elif k.endswith("in"): s.write_number(r, c, v[1], self.f(num_format=self.nf[k[:-2]], **{**base, "font_color": "#1557C0"}))
                else: s.write_number(r, c, v[1], self.f(num_format=self.nf[k], **base))
            elif isinstance(v, dt.date): s.write_datetime(r, c, dt.datetime(v.year, v.month, v.day), self.f(num_format="mmm d, yyyy", align="left", indent=1, **base))
            elif isinstance(v, (int, float)): s.write_number(r, c, v, self.f(num_format="#,##0.##", **base))
            else: s.write_string(r, c, str(v or ""), self.f(text_wrap=lines > 1, indent=1 if c else 0, **base))
