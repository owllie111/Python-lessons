# ex 1
# Istifadəçi sizə "5 salam" şəklində solda ədəd, ortada, boşluq, sağda isə bir input verəcək. Buna əsasən sağdakı yazını istifadəçinin qeyd etdiyi ədəd qədər yazıb, istifadəçiyə qaytarın. Örnək yuxaridakı inputun outputu salam salam salam salam salam

a = "5 salam"
a = a.split(1)
iterated_string = [a[1] for i in range(0, int(a[0]))]

# iterated_string = list()
# for i in range(0, int(string[0])):
#     iterated_string.append(string[1])
print(type(iterated_string))
print(' '.join(iterated_string))

# ------------------------------------------------------------------------------------------------------------------------
# ex 2
# İstifadəçinin girdiyi cümlədəki sözləri tərsinə çevirilmiş şəkildə istifadəçiyə qaytarın. Örnək:
# Input: This is an example!
# Output: sihT si na !elpmaxe
sent = "This is an example!"
sent = sent.split()
rev = [word[::-1] for word in sent]
print(' '.join(rev))

# ------------------------------------------------------------------------------------------------------------------------
# ex 3
# [2384, 12385, 13226, 653, 12362423] list içərisindəki ədədlərin key olduğu və value-ların həmin ədədlərin rəqəm sayı olduğu bir dictionary hazırlayın

l = [2384, 12385, 13226, 653, 12362423]
g = {k: len(str(k)) for k in l}
print(g.items())

# ------------------------------------------------------------------------------------------------------------------------
# ex 4
# -100-dən müsbət 100-ə qədər ədədlər arasında 7-yə bölünən ədədlərin 3-ə vurulmasından ibarət bir list qurun. Bunun üçün range və list comprehensions istifadə edin.

nums = [num * 3 for num in range(-100, 101) if num % 7 == 0]
print(nums)

# ------------------------------------------------------------------------------------------------------------------------
# ex 5
# Istifadəçi sizə bir input vasitəsilə bunun kimi bir məlumat girəcək: input: firstname Elcin, username elchina, birthday 18-08-2000 Bu inputa əsasən yuxarıdakı dictionary-ni update edin ve istifadəçiye gosterin. Misal yuxarıdakı inputa əsasən dictionary son halı aşağıdakı kimi olacaq.

user_info = {
    'firstname': 'Elvin',
    'lastname': 'Huseynov',
    'username': 'elivin_h_ov',
    'password': '12345',
    'birthday': '19-08-1997'
}
str = "firstname Elcin, username elchina, birthday 18-08-2000"
str = str.split(", ")
user_info.update(item.split() for item in str)
print(user_info.items())