w = "Python"
presence = False

for r in w:
    if r == "z" or r == "Z":
        presence = True

if presence:
    print ("The letter z is present in", w)
elif not presence:
    print ("There is no letter z in", w)

# write a code that checks whether there is a letter z in Python.

print ("z" in "Python")