from src.model.categoria_model import Categoria

id_cat = Categoria().adicionar("Doces")
print("ID Categoria:", id_cat)
print("Lista:", Categoria().recuperar())
