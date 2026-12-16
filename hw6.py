# ex 1 
# ferma = ['at', 'qoyun', 'inek', 'at', 'inek', 'qoyun', 'at', 'at', 'keci'] şəklində fermaya sahib bir fermer bizdən bəzi köməkliklər istəyir. Fermerə kömək etmək üçün aşağıdakı tapşırıqları yerinə yetirin.

ferma = ['at', 'qoyun', 'inek', 'at', 'inek', 'qoyun', 'at', 'at', 'keci']

# Fermada keçinin sırasını tapın
print (ferma.index ('keci'))

# Fermadakı heyvanları ad sırasına görə sıralayın
ferma.sort()

# Fermadan bir at çıxarıb, ən sağdan bir toyuq əlavə edin
ferma.remove ('at')
ferma.append ('toyuq')

# Ən soldan bir keci əlavə edin
ferma.insert(0, 'keci')

# Fermanın yarısını dinamik bir şəkildə silin
num = len (ferma) / 2
# first method:
i = 0
while i < num:
    ferma.pop()
    i += 1

# second method:
del ferma[:num]


# ------------------------------------------------------------------------------------------------------------------------
# ex 2
# Yeni gələn ['at', 'qoyun', 'inek', 'inek', 'qoyun'] heyvanları fermaya əlavə edin

elave = ['at', 'qoyun', 'inek', 'inek', 'qoyun']
ferma.extend (elave)

# Fermadakı heyvanları 3 qatına çıxarın
ferma = ferma * 3

# Fermadakı heyvanları tərsinə sıralayın
ferma.reverse()

# Fermadakı ineklerin sayının ümumi fermanın neçə faizi olduğunu tapın
print (f"{ferma.count ('inek') / len (ferma) * 100}%")

# Oxşar fermadan istəyən basqa bir fermerə fermamızın kopyasını verin
diger_ferma = ferma.copy()

# Fermada təmir işi getməlidi, heyvanları çölə çıxarmaq üçün fermanı təmizləyin
ferma.clear()

# ------------------------------------------------------------------------------------------------------------------------
# ex 3
# Aşağıdakı result listinin 0-cı indexinə numbers listi daxilindəki müsbət ədədlərin cəmini, 1-ci indexə isə mənfi ədədlərin cəmini yerləşdirin. 

result = [0, 0]
numbers = [10.2, -32, -5.45, 32, 7, 43, -24.06, -4, -6.33, 62]
for i in numbers:
    if i > 0:
        result[0] += i
    elif i < 0:
        result[1] += i
print (result)

# ------------------------------------------------------------------------------------------------------------------------
# ex 4 
# İstifadəçinin girdiyi ədədi tək ədədlərdən ibarət tərsinə çevirilmiş list şəklinə salın. Listin bütün elementlərinin integer olmasına diqqət edin. Örnək: input: 342558 output: [5, 5, 3]

nums = input ("Enter your number: ")
odd_nums = list()
for i in range (0, len (nums)):
    if nums[i].isdigit() and int(nums[i]) % 2 != 0:
        odd_nums += nums[i]
print (odd_nums)

# numbers = [10.2, -32, -5.45, 32, 7, 43, -24.06, -4, -6.33, 62] list içərisindəki ən böyük və ən kiçik ədədi dinamik şəkildə tapın.
numbers = [10.2, -32, -5.45, 32, 7, 43, -24.06, -4, -6.33, 62]
# this can be true in any language other than python:
nums = [0, 0]
for i in range (0, len (numbers)):
    for j in range (0, len (numbers) - i):
        if numbers[i] >= numbers[i + j]:
            if numbers[i] > nums[0]:
                nums[0] = numbers[i]
        else:
            if numbers[i] < nums[1]:
                nums[1] = numbers[i]
print(nums)

print (max)

# ------------------------------------------------------------------------------------------------------------------------
# ex 5
# Aşağıda tələbələrin semestr nəticələri qeyd edilmişdir. Buna əsasən qeyd olunmuş statistik məlumatları eyni anda print edin.
# Tələbə sayı
# Ümumi ortalama.
# Kəsilən tələbələrin ümumi faizi (51- qiymət alanlar)
# Yüksək nəticə göstərən tələbələrin ümumu faizi (80+ qiymət alanlar)

r = [31, 38, 69, 83, 83, 56, 38, 41, 96, 48, 43, 60, 49, 47, 73, 60, 69, 96, 50, 74]
n = [0, 0, 0, 0]

n[0] = len (r)
for num in r:
    n[1] += num
    if num < 51:
        n[2] += 1
    if num > 80:
        n[3] += 1
print(f"Telebe sayi: {n[0]}\nUmumi ortalama: {n[1] / n[0]}\nKesilen telebelerin umumi faizi: {n[2] / n[0] * 100}%\nYuksek netice gosteren telebelerin umumi faizi: {n[3] / n[0] * 100}%.")