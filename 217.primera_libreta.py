frutas = {
    'manzana':3,
    'pera': 5
}

print(frutas['manzana'])
print(frutas['pera'])
frutas['uva'] = 7
print(frutas['uva'])
print(frutas)
frutas['manzana'] = frutas['manzana'] + 1
print(frutas)
frutas['uva'] = frutas['uva'] + 1
print(frutas)
frutas['palta'] = 8
print(frutas)
frutas ['palta'] = frutas['palta'] + 2
print(frutas)
print(f'{frutas['palta']}')
