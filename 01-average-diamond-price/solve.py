"""Mean price of diamonds for a given cut & color, floored."""
import csv, io, math, urllib.request

URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/diamonds.csv"
CUT, COLOR = "Ideal", "D"   # <- replace with YOUR assigned cut / color

rows = csv.DictReader(io.StringIO(urllib.request.urlopen(URL).read().decode()))
prices = [float(r["price"]) for r in rows if r["cut"] == CUT and r["color"] == COLOR]
print(math.floor(sum(prices) / len(prices)))

# pandas equivalent:
#   import pandas as pd
#   df = pd.read_csv(URL)
#   print(int(df[(df.cut==CUT) & (df.color==COLOR)].price.mean()))
