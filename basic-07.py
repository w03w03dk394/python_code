# 建立
print("..........create dict...........")
dict1 = {"name": "John", "code": 5734, "dept": "sales"}
print(f"dict1 = {dict1}")

# 新增
print("..........add element...........")
dict1['one'] = "this is one"
print(f"dict1 = {dict1}")

dict2 = {}
dict2['one'] = "one"
dict2[2] = "two"
print(f"dict2 = {dict2}")

# 取值
print("..........get element...........")
print(f"dict1['code'] = {dict1['code']}")
print(f"dict2['one'] = {dict2['one']}")
# print(dict1['sample'])                 # KeyError: 'sample'，因為沒有這個key
print(f"dict1.get('sample') = {dict1.get('sample')}")               # None，因為沒有這個key
print(f"dict1.get('sample', 'Not Found') = {dict1.get('sample', 'Not Found')}")  # Not Found，因為沒有這個key

# 修改
print("..........update element...........")
print(f"dict1 = {dict1}")
dict1['name'] = "Bill"
print(f"dict1 = {dict1}")

# 刪除
print("..........delete element...........")
print(f"dict1 = {dict1}")
del dict1['name']
print(f"dict1 = {dict1}")

# 取 key 產生 value
print("..........get keys and values...........")
for key in dict1:
    print(f"{key} -> {dict1[key]}")

# 使用 items() 走訪
print("..........get items...........")
for item in dict1.items():
    #print(f"item = {item}")
    print(f"{item[0]} -> {item[1]}")
for key, value in dict1.items():
    print(f"{key} -> {value}")