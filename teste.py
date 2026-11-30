from src.model.model_pratos import Prato

res = Prato.inserir("prato feito", "arroz, feijao, carne, salada", 20, "principal")
print(res)