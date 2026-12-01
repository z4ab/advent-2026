counter = {}
while True:
    try:
        line = input()
    except EOFError:
        break
    if line == "":
        break
    
    id = int(line)

    counter[id] = 1 + counter.get(id, 0)

# sort by value, not key
sorted_counter = sorted(counter.items(), reverse=False, key=lambda x: x[1])

product = 1
# multiply top 3 elements
for id, v in sorted_counter[:3]:
    product *= id

print(product)
