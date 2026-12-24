# Tools

The same sums as programs. The plugin in `lowboy/` does not use them. They are here to check it: `kitchen.py` reads and writes the kitchen book, the other four do the arithmetic of one job each and print every step.

```
python3 delivery.py invoices.json output_folder kitchen_book.xlsx
```

Needs `openpyxl` and `xlsxwriter`.
