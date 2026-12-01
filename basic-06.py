#!/usr/bin/python     
#coding=utf-8

list_tuple = ('abcd', 786 , 2.23, 'john', 70.2, 786, 786)
tinylist = (123, 'jon')
print(f"list_tuple = {list_tuple}") # 輸出完整列表
print(f"list_tuple[0] = {list_tuple[0]}") # 輸出列表的第一個元素
print(f"list_tuple[1:3] = {list_tuple[1:3]}") # 輸出第二個至第三個的元素
print(f"list_tuple[2:] = {list_tuple[2:]}") # 輸出從第三個開始至列表末尾的所有元素
print(f"tinylist * 2 = {tinylist * 2}") # 輸出列表兩次
print(f"list_tuple + tinylist = {list_tuple + tinylist}") # 打印組合的列表

#走訪
print("..........get elements...........")
print(f"list_tuple[2] = {list_tuple[2]}")
for element in list_tuple:
    print(f"element = {element}")

# list_tuple[2] = "aaaa" # tuple 無法再修改