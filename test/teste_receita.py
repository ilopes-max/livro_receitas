from src.model.receita_model import Receita

id_rec = Receita().adicionar(1, 1, "Bolo de Cenoura", "Misturar tudo e assar por 40 min.")
print("ID Receita:", id_rec)
print("Receitas:", Receita().recuperar(1))
