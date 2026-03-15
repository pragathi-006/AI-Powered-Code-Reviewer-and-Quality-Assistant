#list
l=[1, 2, 3, 4, 5]
print("List contents:", l)
l.append(6)
print(l)
l.insert(4,9)
print(l)
#tuple
t=(1, 2, 3, 4, 5)
print("Tuple contents:", t)
#t[1]=10 This will raise an error because tuples are immutable
s={1, 2, 3, 4, 5}
print("Set contents:", s)
s.add(6)
print(s)
s.remove(3)
print(s)
s.add(5) # Adding a duplicate element will not change the set
print(s)
d={"name":"Kiran", "age":30, "city":"New York","name":"Sony"} # In a dictionary, keys must be unique. If you try to add a key that already exists, it will overwrite the existing value.
print(d)