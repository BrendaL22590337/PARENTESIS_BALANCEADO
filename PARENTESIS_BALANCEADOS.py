def esta_balanceado(expr):
    pila = []  # Creamos una pila vacía

    for c in expr:
        if c == '(':
            pila.append(c)  # Si abre, lo metemos a la pila
        elif c == ')':
            if not pila:     # Si intenta cerrar sin haber abierto
                return False
            pila.pop()       # Si hay algo, lo quitamos (match correcto)

    # Al final, la pila debe quedar vacía
    return len(pila) == 0


# Programa principal
expresion = input("Ingresa la expresión: ")

if esta_balanceado(expresion):
    print("Los paréntesis están balanceados.")
else:
    print("Los paréntesis NO están balanceados.")
