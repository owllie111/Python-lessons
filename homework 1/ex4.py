w = "Python"
presense = False

for r in w:
    if r == "z" or r == "Z":
        presense = True

if presense:
    print ("The letter z is present in", w)
elif not presense:
    print ("There is no letter z in", w)

# write a code that checks whether there is a letter z in Python.