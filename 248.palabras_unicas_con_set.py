frase = input("Escribe una frase: ").lower()
palabras = frase.split()
unicas = set(palabras)

print(f"Frase: {frase}")
print(f"Hay {len(unicas)} palabras únicas")
print(f"Palabras únicas: {unicas}")