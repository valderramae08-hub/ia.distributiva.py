# IA Distributiva Simple
# Clasificación básica de residuos

print("=== IA DE RECICLAJE ===")

residuo = input("Ingrese el tipo de residuo: ").lower()

if residuo in ["botella", "plastico", "envase"]:
    print("Depositar en reciclaje plástico.")
elif residuo in ["papel", "carton", "hoja"]:
    print("Depositar en reciclaje papel.")
elif residuo in ["banana", "comida", "fruta"]:
    print("Depositar en residuos orgánicos.")
else:
    print("No identificado. Consulte las normas de reciclaje.")