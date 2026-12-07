frutas = {
    'manzana' : 3,
    'pera' : 5
}
fruta = 'uva'

if fruta in frutas:
    frutas[fruta] = frutas[fruta] + 1
else:
    frutas[fruta] = 1
print(frutas)