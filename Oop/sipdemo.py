names = ("Alice", "Bob", "Charlie", "David", "Eve")
comps = ("Google", "Microsoft", "Apple", "Amazon", "Facebook")

zipped = zip(names, comps)
print("zipped:", list(zipped))  # This will print the zip object, not the contents
for name, comp in zipped:
    print(f"{name} works at {comp}.")