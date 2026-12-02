from collections import Counter
import csv

with open("input.csv", mode="r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    # Extract all values from the target column
    values = [row["number"] for row in reader]

counts = Counter(values)


print(f"Total unique values: {len(counts)}\n")


for value, count in counts.most_common():
    print(f"{value}: {count}")
