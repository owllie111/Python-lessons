# ex 1 
# 1-dən 100-ə kimi olan bütün ədədlərin toplamını tapın (1+2+3+...+99+100)

sum = 0
for i in range (1, 101):
    sum += i
print (sum)

# ------------------------------------------------------------------------------------------------------------------------
# ex 2
# 100000-dən aşağı doğru gedərək 9999-a bölünən ilk ədədi konsolda göstərin.

for i in range (1, 100_000):
    if (100_000 - i) % 9_999 == 0:
        print ("Result:", (100_000 - i))
        break
    i += 1

# ------------------------------------------------------------------------------------------------------------------------
# ex 3
# 'Men her gun Python oyrenirem' bu stringin saitlər çıxarılmış vəziyyətini konsolda göstərin.

vowels = "aeuio"
parsed_sent = ""
for letter in "Men her gun Python oyrenirem":
    if vowels.find (letter.lower(), 0, len (vowels)) != -1:
        continue
    parsed_sent += letter
print (parsed_sent)

# ------------------------------------------------------------------------------------------------------------------------
# ex 4
# (Orta) İstifadəçinin girdiyi cümlədə neçə heca olduğunu deyən program hazırlayın. Hecaların sayını tapmaq üçün saitlərdən istifadə edin.

sent = input ("Cumle yazin: ")
vowels = "aeiuo"
syl_counter = 0
for letter in sent:
    if vowels.find (letter.lower(), 0, len (vowels)) != -1:
        syl_counter += 1
print (f"Sizin cumlenizde {syl_counter} heca var.")

# ------------------------------------------------------------------------------------------------------------------------
# ex 5
# 'Men her gun Python oyrenirem' cümləsində ki, saitlərin çıxarılmış vəziyyətini tərs çevirib printdə göstərin.

vowels = "aeuio"
parsed_sent = ""
for letter in "Men her gun Python oyrenirem":
    if vowels.find (letter.lower(), 0, len (vowels)) != -1:
        continue
    parsed_sent += letter
print (parsed_sent[::-1])