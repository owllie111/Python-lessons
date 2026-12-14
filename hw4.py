# ex 1
# 1-dən 100-ə kimi olan bütün ədədlərin toplamını tapın (1+2+3+...+99+100)

sum = 0
i = 1

while i < 101:
    sum += i
    i += 1
print ("Sum =", sum)

# a. 100000-dən aşağı doğru gedərək 9999-a bölünən ilk ədədi konsolda göstərin.

i = 100000


while i > 0:
    if i % 9999 == 0:
        print ("First number below 100000 that's divisible by 9999 is", i)
        break
    i -= 1

print ("First number below 100000 that's divisible by 9999 is", i)

# ------------------------------------------------------------------------------------------------------------------------
# ex 2
# 'Men her gun Python oyrenirem' bu stringin saitlər çıxarılmış vəziyyətini konsolda göstərin.

sent = "E Men her gun Python oyrenirem"
i = 0

while i < len (sent):
    if sent[i].lower() == 'a' or sent[i].lower() == 'e' or sent[i].lower() == 'o' or sent[i].lower() == 'i' or sent[i].lower() == 'u':
        i += 1
        continue
    print (sent[i])
    i += 1