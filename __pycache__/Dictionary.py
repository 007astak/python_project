# person={"name":"alice","age":25}
# print(person["age"])
# print(person["name"])
# person["location"]="bangalore"
# print(person)
# del person["age"]
# print(person)
# print(person.items())
# print(person.pop("name"))

L1=["a","b","c","d"]
L2=[10,20,30,40]
disc_2=list(L1+L2)
print(disc_2)

d1={
    "name":"a",
    "age":25,
    "place":"bangalore"
}

d2={
    "nam":"b",
    "ag":30,
    "plac":"chennai"
}

d={**d1,**d2}
print(d)

s={"name":"a","grades":{"math":88,"science":30,"history":50}}

print(s["grades"]["history"])

keys={"a","b","c"}
default="none"
user_dict=dict.fromkeys(keys,default)
print(user_dict)
print(d1)

d1["n"]=d1.pop("name")
print(d2)

age=d2.pop("ag")
print(d2)
# country=d1.pop("country")

place=d2.pop("plac")
print(d2)

print(d1)
d1.clear()
print(d1)