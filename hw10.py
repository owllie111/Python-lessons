# ex 1
# n1 = 15 və n2 = 13. Başqa bir variable yaratmadan aşağıdakı sual işarələrini doludurun.
# print('%s + %s = %s' ??????????)
# Output bu şəkildə olmalıdır: 15 + 13 = 28

def toplama (*args):
    return sum(args)

n1 = 15
n2 = 13
print(f"{n1} + {n2} = {toplama(n1, n2)}")

# ------------------------------------------------------------------------------------------------------------------------
# ex 2
# userData variablendan istifadə edərək aşağıdakı outputu çıxarın
# Hormetli A. E. Serifov, sizin 5326-6644********** nomreli
# kredit kartiniza 341.35AZN odenis edildi.
# Umumi 12,543AZN teskil eden borcunuzdan 2.72% borc silinmisdir!

userData = [
    {
        'debt': 12543,
        'payed': 341.346742,
        'payed_percent': 0.027214122777644904,
        'card_number': '5326-6644-1234-6432',
        'first_name': 'Akif',
        'last_name': 'Serifov',
        'father_name': 'Elekber',
    }
]
def data_prompts(data):
    stmnt = f"""
        Hormetli {data['first_name'][0]}. {data['father_name'][0]}. {data['last_name']}, sizin {data['card_number'][:9].ljust(17, '*')} nomreli
        kredit kartiniza {data['payed']:.2f}AZN odenis edildi
        Umumi {data['debt']:,}AZN teskil eden borcunuzdan {data['payed_percent']:.2%} borc silinmisdir!
    """
    return stmnt
print(data_prompts(userData[0]))

# ------------------------------------------------------------------------------------------------------------------------
# ex 3
# Aşağıdakı outputu çıxaran kod yazın.
#  0         0         0         0
#  1         1         1         1
#  2        10         2         2
#  3        11         3         3
#  4       100         4         4
#  5       101         5         5
#  6       110         6         6
#  7       111         7         7
#  8      1000        10         8
#  9      1001        11         9
# 10      1010        12         a
# 11      1011        13         b
# 12      1100        14         c
# 13      1101        15         d
# 14      1110        16         e
# 15      1111        17         f
# 16     10000        20        10
# 17     10001        21        11
# 18     10010        22        12
# 19     10011        23        13
# 20     10100        24        14
# 21     10101        25        15
# 22     10110        26        16
# 23     10111        27        17
# 24     11000        30        18
# 25     11001        31        19
# 26     11010        32        1a
# 27     11011        33        1b
# 28     11100        34        1c
# 29     11101        35        1d

def systems(n):
    return [n, bin(n)[2:], oct(n)[2:], hex(n)[2:]]

for n in range(0, 30):
    nums = systems(n)
    print(f"{nums[0]:^8}  {nums[1]:^8}  {nums[2]:^8}  {nums[3]:^8}")