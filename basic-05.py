# 宣告list
print(".......1.......")
list_data = ['abcd', 786, 2.23, 'john', 70.2, 786, 786]
print(f"list_data = {list_data}")
tinylist = [123, 'joe']
print(f"tinylist = {tinylist}")
print(f"list_data[0] = {list_data[0]}")
print(f"list_data[1:3] = {list_data[1:3]}")
print(f"list_data[2:] = {list_data[2:]}")
print(f"list_data * 2 = {list_data * 2}")
print(f"list_data + tinylist = {list_data + tinylist}")

# update
print(".......2.......")
print(f"list_data = {list_data}")
list_data[2] = "aaaa"
print(f"list_data = {list_data}")

# delete
print(".......3.......")
print(f"list_data = {list_data}")
del list_data[1]
print(f"list_data = {list_data}")

# append
print(".......4.......")
print(f"list_data = {list_data}")
list_data.append("dddd")
print(f"list_data = {list_data}")

# insert
print(".......5.......")
print(f"list_data = {list_data}")
list_data.insert(2, "eeee")
print(f"list_data = {list_data}")

# 走訪
print(".......6.......")
print(f"list_data[2] = {list_data[2]}")
for e in list_data:
    print(f"e = {e}")

print(".......7.......")
print(f"count of 786: {list_data.count(786)}")