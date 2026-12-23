# Aşağıdakı kodda sual işarələrinin yerini doldurun. Örnək outputa nəzər yetirərək nəticənin həmin formada alınmasına diqqət edin.

animal = input('Ferma admin paneline xos geldiniz. Axtardiginiz heyvani daxil edin: ')
farm = ('inek', 'keci', 'at', 'at', 'at', 'keci', 'at', 'qoyun', 'at', 'keci', 'at', 'toyuq', 'inek', 'keci', 'at', 'toyuq', 'inek', 'toyuq', 'inek', 'toyuq', 'keci', 'toyuq', 'qoyun', 'keci', 'keci', 'qoyun', 'at', 'qoyun', 'inek', 'at', 'keci', 'qoyun', 'inek', 'keci', 'qoyun', 'inek', 'toyuq', 'at', 'toyuq', 'keci', 'inek', 'toyuq', 'at', 'toyuq', 'at', 'keci', 'qoyun', 'keci', 'keci', 'inek')
qiymetler = {'at': 1200, 'inek': 900, 'toyuq': 50, 'keci': 300, 'qoyun': 150}
text = f"""
Axtarilan Heyvan: {animal}\n{'-' * 20}
Fermadaki {animal} sayi:  {farm.count(animal)}
Diger heyvanlara olan faizi: {farm.count(animal) / len(farm):.2%}
{animal.title()} umumi qiymeti: {qiymetler[animal] * farm.count(animal):,} AZN
"""
print(text)

# Axtarilan Heyvan: At
# --------------------
# Fermadaki at sayi:  12
# Diger heyvanlara olan faizi: 24.00%
# At umumi qiymeti: 14,400 AZN