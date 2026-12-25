# ex 1
# girilen stringlerin ilk herfini boyudub, birlisdiren bir funksiya hazirlayin.

def upunion(*args):
    acronym = ''
    for word in args:
        acronym += word.title()[0]
    return acronym

print(upunion('birlesmis', 'milletler', 'teskilati'))

# ------------------------------------------------------------------------------------------------------------------------
# ex 2
# girilen stringi qeyd edilen sekilde deyisen bir funksiya hazirlayin

def chstr(cumle, **kwargs):
    for soz, deyishme in kwargs.items():
        if cumle.find(soz) != -1:
            cumle = cumle.replace(soz, deyishme)
    print(cumle)

chstr('Kitabi sehve-sehve oxumalisan ki, orgenesen', sehve = 'sehife', orgen = 'oyren')

# ------------------------------------------------------------------------------------------------------------------------
# ex 3
# birinci argument ilk qiymeti, ikinci argument ise yeni qiymeti gosterir. yeni qiymetin ilkinden nece faiz ferqlendiyini print eden funksiya duseldin.

def find_percent(kohne, yeni):
    faiz = abs((yeni - kohne) / kohne)
    if yeni > kohne:
        print(f"qiymet {faiz:.0%} artmisdir")
    elif yeni < kohne:
        print(f"qiymet {faiz:.0%} azalmisdir")
    else:
        print("qiymet deyishmemisdir")

find_percent(200, 60)

# ------------------------------------------------------------------------------------------------------------------------
# ex 4
# girilen listin en boyuk ededinden en kiciyini cixarib, netice veren bir funksiya hazirlayin.

def big_dif_sml(nums):
    print(f"{max(nums) - min(nums)}")

big_dif_sml([6, 3, 8, 9, 2])

# ------------------------------------------------------------------------------------------------------------------------
# ex 5
# uc reqemli ededleri soze ceviren bir funksiya hazirlayin. 

eded_adlari = {
    0: {
        "1": "bir",
        "2": "iki",
        "3": "uc",
        "4": "dord",
        "5": "bes",
        "6": "alti",
        "7": "yeddi",
        "8": "sekkiz",
        "9": "doqquz"
    },
    1: {
        "1": "on",
        "2": "iyirmi",
        "3": "otuz",
        "4": "qirx",
        "5": "elli",
        "6": "altmis",
        "7": "yetmis",
        "8": "seksen",
        "9": "dogsan"
    },
    2: {
        "1": "yuz",
        "2": "iki yuz",
        "3": "uc yuz",
        "4": "dord yuz",
        "5": "bes yuz",
        "6": "alti yuz",
        "7": "yeddi yuz",
        "8": "sekkiz yuz",
        "9": "doqquz yuz"
    }
}

def eded_cevir(eded):
    eded = str(eded)
    cevirilmis_eded = eded_adlari[2][eded[0]] + " " + eded_adlari[1][eded[1]] + " " + eded_adlari[0][eded[2]]
    return cevirilmis_eded

print(eded_cevir(658))

#     0:{1:'bir',2:"iki",3:"uc",4:"dord",5:"bes",6:"alti",7:"yeddi",8:"sekkiz",9:"doqquz"},
#     1:{1:'on',2:"iyirmi",3:"otuz",4:"qirx",5:"elli",6:"altmis",7:"yetmis",8:"seksen",9:"doxsan"},
#     2:{1:'yuz',2:"ikiyuz",3:"ucyuz",4:"dordyuz",5:"besyuz",6:"altiyuz",7:"yeddiyuz",8:"sekkizyuz",9:"doqquzyuz"},
#     3:{1:'min',2:"ikimin",3:"ucmin",4:"dordmin",5:"besmin",6:"altimin",7:"yeddimin",8:"sekkizmin",9:"doqquzmin"},

# }

# def get_number_name(eded):
#     revnum=str(eded)[::-1]
#     result=' '
#     for index, digit in enumerate(revnum):
#         if digit =='0':
#             continue
#         word=eded_ad.get(index).get(int(digit))
#         result=word+""+result
#     return result

# print(get_number_name(2402))

# ------------------------------------------------------------------------------------------------------------------------
# ex 6
# verilmis ededleri tersine cevirib toplayan bir funksiya hazirlayin.

def get_reversed_sum(*args):
    sum = 0
    for arg in args:
        sum += int(str(arg)[::-1])
    return sum

print(get_reversed_sum(123, 567, 562))