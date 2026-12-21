# ex 1
# Aşağıdakı fake databazanı istifadə edərək login sistemi qurun.

users = [
    {'name': 'Akif', 'username': 'a456', 'password': '1234', 'blocked': False},
    {'name': 'Senan', 'username': 'sm_ov', 'password': '5423s', 'blocked': False},
    {'name': 'Kamal', 'username': 'km123', 'password': '34-kk-325', 'blocked': True}
]

# istifadəçi username səhv girərsə belə bir istifadəçi yoxdur deyin və
# şifrəni səhv girərsə şifrəniz yanlışdır deyin və
# əgər blok olunubsa siz daxil ola bilməzsiniz deyin və
# əgər hər şey qaydasındadırsa “filankes giriş etdiniz” deyin

correct_username = False
user = None
username = input("Enter your username: ")
for i in range(0, len(users)):
    if users[i].get('username') == username:
        correct_username = True
        user = i
if correct_username == False:
    print("Bele istefadeci yoxdur")
else:
    password = input(f"Welcome back, {users[user].get('name')}, enter your password: ")
    if users[user].get('password') != password:
        print("Sifreniz yanlisdir.")
    else:
        if users[user].get('blocked') == True:
            print("Siz daxil ola bilmezsiniz, hesabiniz blok olunub.")
        else:
            print("Filankes giris etdiniz.")

# ------------------------------------------------------------------------------------------------------------------------
# ex 2
# Bunları terminalda göstərin
# İstifadəçinin boyunu 1sm artırın
# Telefonun markasını dəyişərək Samsung edin
# İstifadəçinin adını silin
# İstifadəçinin ilk sifarişini silin
# İstifadəçinin sifarişlərinin əvvəlinə ball əlavə edin
# Sonuna headphones əlavə edin

user = { 
    'name': 'Elnur',
    'height': 179,
    'phone': {
        'model': 'Iphone',
    },
    'orders': ['book', 'mouse', 'mousepad']
}
user.update({'height': user.get('height') + 1})
user.get('phone').update({'model': 'Samsung'})
user.pop('name')
user.get('orders').pop(0)
user.get('orders').insert(0, 'ball')
user.get('orders').append('headphones')
print(user.items())

# ------------------------------------------------------------------------------------------------------------------------
# ex 3
# Yuxarıdakı arrayı dinamik olaraq ["Resul Serifov", 25] vəziyyətinə gətirin

info = ["Resul", "Serifov", 35]
info.pop()
info[0] = " ".join(info)
info.pop()
info.append(25)
print(info)

# Yuxarıdakı arrayı dinamik olaraq ["Resul Serifov", 25] vəziyyətinə gətirin

info=[' '.join(info[:2]),25]

print(info)

# ------------------------------------------------------------------------------------------------------------------------
# ex 4
# Aşağıdakı datada məhsulların ad və qiymətləri qeyd olunmuşdur.

shop = {
	        "t-shirt" : 59.00,
			"jeans" : 75.00,
			"sweatshirt" : 60.00, 
			"shoes" : 124.99, 
			"jacket" : 154.90
		}

# Dictionary əsasən istifadəçi sizə məhsul adı girəcək. Bu məhsulun mağazada olan qiymətini göstərən proqram hazırlayın. Girilən məhsul mağaza da olmadığı halda "None" qaytarın.
# Mağazaya yeni məhsullar və qiymətlərini əlavə edin.
# Mağazada nə qədər məhsul olduğunu göstərin
# Məhsulların qiymətini 30% artırıb yeni qiymətləri mağazaya əlavə edin.

productName = input("Mehsulun adini daxil edin: ")
searchProductName = None

for key, value in shop.items():
    if key == productName:
        searchProductName = value
        print(value)
if not searchProductName:
    print("Mehsul tapilmadi ")

shop.update({'ball':73,'mouse':150})
print(shop)

print(len(shop))

for item,qiymet in shop.items():
    shop[item]=qiymet*1.3

print(shop)