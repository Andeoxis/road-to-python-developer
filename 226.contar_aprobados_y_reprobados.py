notas = [5,8,3,10,6,4,9,2]
dic_de_notas = {}
dic_de_notas['aprobados'] = 0
dic_de_notas['reprobados'] = 0
print(type(notas))
print(type(dic_de_notas))

notas = [5, 8, 3, 10, 6, 4, 9, 2]
dic_de_notas = {'aprobados': 0, 'reprobados': 0}

for nota in notas:
    if nota >= 6:
        dic_de_notas['aprobados'] = dic_de_notas['aprobados'] + 1
    else:
        dic_de_notas['reprobados'] = dic_de_notas['reprobados'] + 1

print(f"aprobados: {dic_de_notas['aprobados']}")
print(f"reprobados: {dic_de_notas['reprobados']}")
        
    