thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}

#Refer to value by using the key
print(thisdict["brand"]) #>> Ford
print(thisdict["model"]) #>> Mustang
print(thisdict["year"])  #>> 1964
#Method get() returns the value of mentioned key
value1 = thisdict.get("brand"); print(value1) #>> Ford
value2 = thisdict.get("model"); print(value2) #>> Mustang
value3 = thisdict.get("year");  print(value3) #>> 1964

#In case of duplicated item: the Last duplicated item is returned
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964,
    "year": 2020
}
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 2020}

print(len(thisdict))  #>> 3
print(type(thisdict)) #>> <class 'dict'>

#Another way to create dictionary with different data types: string, int, boolean, list
thisdict = dict(brand="Ford", electric=False, year=1964, colors=["red", "white", "blue"])
print(thisdict) #>> {'brand': 'Ford', 'electric': False, 'year': 1964, 'colors': ['red', 'white', 'blue']}

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}

#Method keys(): returns all keys declared in the dictionary
dict_keys = thisdict.keys()
print(dict_keys) #>> dict_keys(['brand', 'model', 'year'])
thisdict["color"] = "white"
print(thisdict)  #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 1964, 'color': 'white'}
print(dict_keys) #>> dict_keys(['brand', 'model', 'year', 'color'])

thisdict = dict(brand="Ford", model="Mustang", year=1964)
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}

#Method values(): returns all values declared in the dictionary
dict_values = thisdict.values()
print(dict_values) #>> dict_values(['Ford', 'Mustang', 1964])
thisdict["year"] = 2020
print(thisdict)    #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 2020}
print(dict_values) #>> dict_values(['Ford', 'Mustang', 2020])

thisdict = dict(brand="Ford", model="Mustang", year=1964)
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}

#Two methods to update/add a value of key: direct access or by using direct method update()
thisdict["year"] = 2020
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 2020}
thisdict.update({"year": 1964})
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}

thisdict["color"] = "white"
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 1964, 'color': 'white'}
thisdict.update({"color": "blue"})
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 1964, 'color': 'blue'}

thisdict = dict(brand="Ford", model="Mustang", year="1964")
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': '1964'}

#Two ways to loop keys in the dictionary: direct access or via method keys()
for key in thisdict:
    print(key) #>> brand
               #>> model
               #>> year
for key in thisdict.keys():
    print(key) #>> brand
               #>> model
               #>> year
    
#Two ways to loop values in the dictionary: direct access or via method values()
for key in thisdict:
    print(thisdict[key]) #>> Ford
                         #>> Mustang
                         #>> 1964
for value in thisdict.values():
    print(value) #>> Ford
                 #>> Mustang
                 #>> 1964
    
#Loop keys and values in the dictionary by using method items()
for key, value in thisdict.items():
    print(key, value) #>> brand Ford
                      #>> model Mustang
                      #>> year 1964
                      
#Copy a dictionary by using two methods copy() and dict()
first_copy = thisdict.copy()
print("first_copy:", first_copy) #>> first_copy: {'brand': 'Ford', 'model': 'Mustang', 'year': '1964'}
second_copy = dict(thisdict)
print("second_copy:", second_copy) #>> second_copy: {'brand': 'Ford', 'model': 'Mustang', 'year': '1964'}

#Method clear(): removes all elements from a dictionary
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': '1964'}
thisdict.clear()
print(thisdict) #>> {}

thisdict = dict(brand="Ford", model="Mustang", year=1964)
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}

#Method pop(key): removes the item with the specified key and returns its value.
removed = thisdict.pop("model"); print(removed) #>> Mustang
print(thisdict) #>> {'brand': 'Ford', 'year': 1964}

thisdict = dict(brand="Ford", model="Mustang", year=1964)
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}
thisdict["color"] = "white"
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 1964, 'color': 'white'}

#Method popitem(): removes the last inserted item and returns it as a (key, value) pair
removed = thisdict.popitem(); print(removed) #>> ('color', 'white')
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}

#Method dict.fromkeys(): creates and return new dictionary using the specified keys and a single shared value
x = ("key1", "key2", "key3")
y = 0
newdict = dict.fromkeys(x) #>> None as default
print(newdict) #>> {'key1': None, 'key2': None, 'key3': None}
newdict = dict.fromkeys(x, y)
print(newdict) #>> {'key1': 0, 'key2': 0, 'key3': 0}

#Method setdefault(key, value): retuns the value of the specified key
exist_key = thisdict.setdefault("brand", "Ford"); print(exist_key) #>> Ford
exist_key = thisdict.setdefault("year", "2020"); print(exist_key)  #>> 1964
#If the key not exists, it creates the key with the given value then returns that value
notexist_key = thisdict.setdefault("color", "white")
print(notexist_key)
print(thisdict) #>> {'brand': 'Ford', 'model': 'Mustang', 'year': 1964, 'color': 'white'}