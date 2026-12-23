# ex 1
# kart = “5382-1739-9201-9017” bank kartı məlumatını daşıyan variablein ilk 8 nömrəsini ulduzlanmış şəkildə print edin.
# For the variable `kart = "5382-1739-9201-9017"` (containing bank card information), print the first 8 digits with the remaining characters replaced by asterisks.

kart = "5382-1739-9201-9017"
cens_substr = kart.split("-", 2)
print (cens_substr[2].rjust(len(kart), "*"))

print(kart[9:].rjust(17, "*"))

print ("*" * 4 + "-" + "*" * 4 + "-" + cens_substr[2])

# ------------------------------------------------------------------------------------------------------------------------
# ex 2
# 15 ədədinin 4-ə bölünməsindən çıxan qalığın kubunu tapın.
# Find the cube of the remainder obtained when 15 is divided by 4.

print ((15 % 4) ** 3)

# ------------------------------------------------------------------------------------------------------------------------
# ex 3
# 256.91872 ədədinin nöqtədən sonrakı və əvvəlki 2-ci ədədə qədər yuvarlaqlaşdırın. (2 fərqli cavab almalısınız)
# Round the number 256.91872 to the second digit before the decimal point and to the second digit after the decimal point. (You should obtain 2 different results.)

a = 256.91872
print (f"after decimal point: {a:.2f}, before decimal point: {round(a, -1)}")

# 34 ədədinin əvvəlinə string metodlarının köməyilə 3 sıfır əlavə edin.
# Using string methods, add three zeros to the beginning of the number 34.

print ("34".zfill (5))

# ------------------------------------------------------------------------------------------------------------------------
# ex 4
# Verilen floatın tam hissəsinin neçə ədəddən ibarət olduğunu göstərən program hazırlayın. Bunun üçün input və print funksiyalarından istifadə edin.
# Create a program that determines the number of digits in the integer part of a given float value. Use the `input()` and `print()` functions for this.

# through a string method:
num = input ("Enter a float number: ")
print (len(num.split(".")[0]))

# through a float method:
num = float (input ("Enter a float number: "))
print (len(str(f"{num:.0f}")))

# ------------------------------------------------------------------------------------------------------------------------
# ex 5
# Verilen websaytın əvvəlindəki https://www və sonundakı .az hissələrini silən və istifadəçiyə göstərən program hazırlayın. (input və print ilə)
# Create a program that removes the "https://www" prefix and the ".az" suffix from a given website URL and displays the result to the user. (Use `input()` and `print()`.)

link = input ("Type in any website: ")
print (link.removeprefix ("https://www.").removesuffix (".az"))

# ------------------------------------------------------------------------------------------------------------------------
# ex 6
# İstifadəçinin girdiyi ədədin həm 7 həm 3 həm də 8-ə eyni anda bölünüb bölünmədiyini istifadəçiyə bildirən kod yazın.
# Write code that checks whether a number entered by the user is divisible by 7, 3, and 8 simultaneously, and informs the user of the result.

num = int (input ("Enter an integer: "))
print (f"Division by 7: {num % 7 == 0}\nDivision by 3: {num % 3 == 0}\nDivision by 8: {num % 8 == 0}")

# ------------------------------------------------------------------------------------------------------------------------
# ex 7
# Verilen şəxsiyyət vəsiqəsinin düzgünlüyünü yoxlayan kod yazın. Şəxsiyyət vəsiqəsi:
# Şəxsiyyət vəsiqəsi 10 characterdən ibarət olmalıdır. 
# Bunun ilk 3 hərfi hərhansı bir ölkənin qısaltması olmalıdır. Misal AZE, TUR, USA. Həmin qısaltmalar böyük hərflə yazılan ingilis şriftləridir. 
# Daha sonrakı 7 character isə ancaq rəqəmlərdən ibarət olmalıdır
# Write a code to validate an identification document (ID). The ID must meet the following criteria:
# The ID must consist of exactly 10 characters.
# The first 3 characters must be an abbreviation for a country (e.g., AZE, TUR, USA). These abbreviations must consist of uppercase English letters. 
# The subsequent 7 characters must consist exclusively of digits.

id = "AZE4837492"
if len(id) == 10 and id[:3].isalpha() and id[:3].isupper() and id[3:].isdigit():
    print("the id is valid.")
else:
    print("the id is invalid.")

# ------------------------------------------------------------------------------------------------------------------------
# ex 8
# Bank sistemi hazılayrsınız və istifadəçinin aldığı kredit miqdarına görə ödəyəcəyi yekun borcu hesablamalsınız. Faizlər aşağıdakı kimidir:
# 2000 AZN altına kredit verilmir
# 2000 - 10000 AZN arası 5 faiz
# 10000 - 50000 AZN arası 4 faiz
# 50000 - 200000 AZN arası 3 faiz
# 200000 - 500000 AZN arası 2 faiz
# 500000 AZN yuxarısında kredit verilmir
# Örnək hesablama 13000 kredit alan şəxs yekunda 13520 AZN ödəniş edəcək
# You are developing a banking system and need to calculate the total debt a user must repay based on the loan amount they receive. The interest rates are as follows:
# Loans under 2,000 AZN are not granted.
# 5% for amounts between 2,000 and 10,000 AZN.
# 4% for amounts between 10,000 and 50,000 AZN.
# 3% for amounts between 50,000 and 200,000 AZN.
# 2% for amounts between 200,000 and 500,000 AZN.
# Loans above 500,000 AZN are not granted.
# Example calculation: A person who takes out a loan of 13,000 AZN will pay a total of 13,520 AZN.

loan = int(input("İstediyiniz kredit meblegini daxil edin (AZN): "))
if loan < 2000:
    print("Kreditiniz cox asagidir, ala bilmezsiz.")
elif loan in range(2000, 10000):
    print(f"Kredit muracietiniz qebul edilib. {loan * 1.05} AZN qaytarmalisiniz.")
elif loan in range(10000, 50000):
    print(f"Kredit muracietiniz qebul edilib. {loan * 1.04} AZN qaytarmalisiniz.")
elif loan in range(50000, 200000):
    print(f"Kredit muracietiniz qebul edilib. {loan * 1.03} AZN qaytarmalisiniz.")
elif loan in range(200000, 500000):
    print(f"Kredit muracietiniz qebul edilib. {loan * 1.02} AZN qaytarmalisiniz.")
else:
    print("Kreditiniz cox yuxaridir, ala bilmezsiz.")

# ------------------------------------------------------------------------------------------------------------------------
# ex 10
# 1)Istifadecinin sifresinin duzgun olub olmadigini yoxlayan kod yazin.
# Sifre asagidaki qaydalara uymalidir.
# Eger uymazsa istifadeciye sehvini print ederek bildirin :
# a)En az 8 en cox 40 xarakterden ibarek olmalidir.
# b)ancaq ingilis sriftlerinden ibaret olmalidir
# c)Ancaq herf ve reqemlerden ibaret olmalidir.
# d)Mutleq sekilde 1 boyuk ve 1 kicik herf olmalidir.
# e)Mutleq sekilde 1 herf ve en az 1 reqem olmalidir.

latin_letters = "abcdefghijklmnopqrstuvwxyz"
password = input("Set up your password: ")
if len (password) not in range (8, 41):
    print ("Error! Password must be between 8 and 40 characters.")
else:
    if not password.isalnum():
        print ("Error! Password must consist of letters and numbers only.")
    else:
        letters = ""
        numbers = ""
        lower = 0
        upper = 0
        for c in password:
            if c.isalpha(): letters += c
            else: numbers += c
        if not password.isalnum():
            print ("Error! Password must contain at least one letter and one number characters.")
        else:
            non_eng_counter = 0
            for char in letters:
                if char.lower() not in latin_letters:
                    non_eng_counter += 1
                if char.isupper(): upper += 1
                if char.islower(): lower += 1
            if non_eng_counter > 0:
                print ("Error! Password must consist of only English characters.")
            else:
                if upper == 0 or lower == 0:
                    print ("Error! Password must contain at least 1 uppercase letter and 1 lowercase letter.")
                else:
                    print ("Password has been successfully set up!")

# 2)(Orta) Istifadeciden nomre isteyen bir proqram hazirlayin.
# Nomreler +994 ile baslamali ve uzunlugu 13 ededden ibaret olmalidir.
# Ilk xarakteri olan + cixmaq sertile ile ancaq ededlerden ibaret olmalidir

nomre = input("Nomrenizi daxil edin: ")
if not nomre[1:].isdigit():
    print("Error! Nomreniz ancaq ededlerden ibaret olmalidir.")
else:
    if nomre[0:3] != '+994' and len(nomre) != 13:
        print("Error! Nomreniz etibarli deyil.")
    else: 
        print("Tebrikler! Nomreniz daxil olunub.")

# 3-cu sual 
# Metni daxil edin :sehvelerden xosuma gelen sehve bu sehvedir
# deyismek istediyin sozu daxil edin :sehve
# neye deyismek istediyinizi girin:sehife
# netice:sehifelerden xosuma gelen sehife bu sehifedir

deyer = "sehvelerden xosuma sehve bu sehvedir"
soz = "sehve"
deyishme = "sehife"
deyer = deyer.replace(soz, deyishme)
print(deyer)
