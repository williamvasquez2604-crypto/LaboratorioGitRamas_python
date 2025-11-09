# app.py - Versión base (main)

def leer_ventas():
    return [120.0, 50.5, 300.0, 89.9, 40.0]

def validar_montos(montos):
    validados =[]
    for i, m in enumerate(montos):
        try:
            valor = float(m)
            if valor < 0:
                print(f"[AVISO] monto negativo en posición {1}: {m} -> 0")
                valor =0.0
            validados.append(valor)
        except Exception:
            print(f"[AVISO] monto inválido en posición {i}: {m} -> 0")
            validados.append(0.0)
    return validados