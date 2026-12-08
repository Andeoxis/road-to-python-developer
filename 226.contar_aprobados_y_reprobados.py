notas = [5,8,3,10,6,4,9,2]
dic_de_notas = {}
dic_de_notas['aprobados'] = 0
dic_de_notas['reprobados'] = 0
print(type(notas))
print(type(dic_de_notas))

for nota in notas:
    if nota >= 6:
        print(f'aprobado {nota}')
    else:
        print(f'repobado con {nota}')
    