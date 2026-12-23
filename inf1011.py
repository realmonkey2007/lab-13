1
rept = {"python" : " питон",
 "anaconda" : "анаконда",
 "tortoize" : " черепаха" }
rept['snake'] = ' змея'
rept['tortoise'] = rept['tortoize']
del rept['tortoize']
for eng, rus in rept.items():
  print(f'{rus.strip().capitalize()} по-английски будет {eng}.')

2
cnt = ["Andorra", "Belarus", "Denmark",
 "Kenya", "Jamaica", "Romania"]
fh = [1.0, 6.0, 1.0, 4.0, 2.5, 2.0]
slov = {}
for i in range(6):
  slov[cnt[i]] = fh[i]
print(slov)

3
pairs = [(2, 4), (4, 6), (0, 1), (5, 2), (9, 1), (3, 8)]
calc = {}
for a,b in pairs:
    calc[(a, b)] = a * b
print(calc)

4
grades = {'Anna': 4, 'Bob': 3, 'Claire': 5, 'Dick': 2, 'Elena': 5,
 'Fred': 5, 'George': 4, 'Kristina': 3, 'Nick': 2,
 'Ursula': 4, 'Viktor': 5}
excel = []
good = []
satisf = []
bad = []
for name, grade in grades.items():
  print(f'{name}: {grade}')
  if grade == 5:
    excel.append(name)
  elif grade == 4:
    good.append(name)
  elif grade == 3:
    satisf.append(name)
  else:
    bad.append(name)
print('Отличники:', excel)
print('Хорошисты:', good)
print('Троечники:', satisf)
print('Двоечники:', bad)

