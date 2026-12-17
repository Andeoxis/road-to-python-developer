libros = [
    {"titulo": "python", "autor": "ana"},
    {"titulo": "java", "autor": "luis"},
    {"titulo": "html", "autor": "maria"},
]
for libro in libros:
    print(libro["titulo"], "-", libro["autor"])
titulo = input("Titulo nuevo: ").lower()
autor = input("Autor nuevo: ").lower()
libros.append({"titulo": titulo, "autor": autor})
print("\nLista final:")
for libro in libros:
    print(libro["titulo"], "-", libro["autor"])
print("Total de libros:", len(libros))
print("Primer libro:", libros[0])