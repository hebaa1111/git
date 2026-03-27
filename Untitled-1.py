def diviser(a, b):
    try:
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Les deux arguments doivent être des nombres")
        if b == 0:
            raise ZeroDivisionError("Division par zéro impossible")
        
        return a / b

    except ZeroDivisionError:
        print("Erreur : division par zéro impossible")
        return None
    except TypeError:
        print("Erreur : les deux arguments doivent être des nombres")
        return None
    
