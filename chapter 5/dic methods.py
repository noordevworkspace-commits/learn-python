mark = {
     
     "noor" : 100  , 

     "harry" : 60 , 

     " joy" : 75 ,
      0:  "harry"

}

#  1. mark.items() -> Returns a list of (key, value) tuples



print( mark. items())



# 2. mark.keys() -> Returns a list containing all dictionary keys


print(mark.keys())




# # 3. mark.values() -> Returns a list containing all dictionary values



print(mark.values())


# 4. mark.update({"key": "value"}) -> Updates existing keys or adds new key-value pairs




mark.update ({"noor" : 99  , "renuca " : 100})  

# .update() updates existing keys ("noor") AND 
# adds new key-value pairs ("renuca ") if they don't exist yet!
print (mark )



# 5. mark.get("key") -> Returns the value of the specified key (returns None instead of crashing if missing!


print (mark.get("noor"))


# Both return 99 if "noor" exists, EXCEPT if the key is missing:
# mark.get("noor") -> safely returns None (no crash)
# mark["noor"]     -> crashes with a KeyError





mark = {
    "noor": 100,
    "harry": 60,
    " joy": 75,
    0: "harry"
}

# 1. mark.pop("key") -> Deletes the key YOU choose ("harry") and returns ONLY its value (60)
removed_mark = mark.pop("harry")
print("Removed mark:", removed_mark)  # Output: 60
print(mark)                           # Output: {'noor': 100, ' joy': 75, 0: 'harry'}

# 2. mark.popitem() -> Automatically deletes the LAST item (0: "harry") and returns a (key, value) tuple
last_item = mark.popitem()
print("Last item removed:", last_item)  # Output: (0, 'harry')
print(mark)                             # Output: {'noor': 100, ' joy': 75}
