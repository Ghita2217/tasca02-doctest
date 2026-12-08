"""
TASCA 02 - M0485 Programació - Bloc 2 - Funcions amb return
Fitxer: ex2.py

Programa amb menú que crida funcions que retornen valors.
Els casos de prova de les funcions estan fets amb Doctest.
Per executar-los:  python3 -m doctest -v ex2.py
"""


def introduir_int_segur(missatge, minim=None, maxim=None):
    """
    Demana a l'usuari un número enter de forma segura.

    Args:
        missatge (str): Text a mostrar a l'usuari
        minim (int, opcional): Valor mínim acceptat
        maxim (int, opcional): Valor màxim acceptat

    Returns:
        int: Número enter vàlid introduït per l'usuari

    Exemple (no es pot comprovar amb Doctest perquè fa servir input()):
        >>> introduir_int_segur("Introdueix la teva edat: ", 0, 120) # doctest: +SKIP
        Introdueix la teva edat: 25
        25
    """
    ok = False
    valor = 0
    while not ok:
        text = input(missatge)
        if not text.isdigit():
            print("Has d'introduir un número enter.")
        else:
            valor = int(text)
            if minim is not None and valor < minim:
                print("El número ha de ser més gran o igual que", str(minim) + ".")
            elif maxim is not None and valor > maxim:
                print("El número ha de ser més petit o igual que", str(maxim) + ".")
            else:
                ok = True
    return valor


def comptar_majuscules_minuscules(cadena):
    """
    Compta les lletres majúscules i minúscules d'una cadena.

    Args:
        cadena (str): Cadena de text a analitzar

    Returns:
        tuple: (majúscules, minúscules)

    Exemples:
        >>> comptar_majuscules_minuscules('Una Cadena De Prova')
        (4, 12)
        >>> comptar_majuscules_minuscules('')
        (0, 0)
        >>> comptar_majuscules_minuscules('ABC abc 123 !?')
        (3, 3)
        >>> comptar_majuscules_minuscules('1234 !!!')
        (0, 0)
    """
    majuscules = 0
    minuscules = 0
    for lletra in cadena:
        if lletra.isupper():
            majuscules = majuscules + 1
        elif lletra.islower():
            minuscules = minuscules + 1
    return (majuscules, minuscules)


def es_any_traspas(a):
    """
    Determina si un any és de traspàs.

    Regles:
    - Divisible per 4, però no per 100,
    - excepte si és divisible per 400.

    Args:
        a (int): Any a comprovar

    Returns:
        bool: True si és any de traspàs, False en cas contrari

    Exemples:
        >>> es_any_traspas(2000)
        True
        >>> es_any_traspas(1900)
        False
        >>> es_any_traspas(2024)
        True
        >>> es_any_traspas(2023)
        False
        >>> es_any_traspas(2400)
        True
        >>> es_any_traspas(2100)
        False
    """
    return (a % 4 == 0 and a % 100 != 0) or a % 400 == 0


def comptar_dies_mes(mes, a):
    """
    Retorna el nombre de dies d'un mes en un any determinat.

    Args:
        mes (int): Número del mes (1-12)
        a (int): Any a considerar

    Returns:
        int: Nombre de dies del mes

    Exemples:
        >>> comptar_dies_mes(2, 2024)   # Febrer en any de traspàs
        29
        >>> comptar_dies_mes(2, 2023)   # Febrer en any normal
        28
        >>> comptar_dies_mes(4, 2023)   # Abril
        30
        >>> comptar_dies_mes(1, 2023)   # Gener
        31
        >>> comptar_dies_mes(12, 2023)  # Desembre
        31

    Nota: Utilitza la funció es_any_traspas() per al febrer.
    """
    # Llista amb els dies de cada mes (la posició 0 correspon a al gener)
    dies = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    resultat = dies[mes - 1]
    if mes == 2 and es_any_traspas(a):
        resultat = 29
    return resultat


def es_num_perfecte(numero):
    """
    Comprova si un número és perfecte.

    Un número perfecte és igual a la suma dels seus divisors
    positius propis (excloent el número mateix).

    Args:
        numero (int): Número a comprovar (enter positiu)

    Returns:
        bool: True si és perfecte, False en cas contrari

    Exemples:
        >>> es_num_perfecte(6)    # 1+2+3 = 6
        True
        >>> es_num_perfecte(28)   # 1+2+4+7+14 = 28
        True
        >>> es_num_perfecte(12)
        False
        >>> es_num_perfecte(1)
        False
        >>> es_num_perfecte(496)
        True
    """
    suma = 0
    for divisor in range(1, numero // 2 + 1):
        if numero % divisor == 0:
            suma = suma + divisor
    return numero > 1 and suma == numero


def mostrar_menu():
    """
    Mostra el menú principal per pantalla.

    No té Doctest perquè no retorna res: només fa print.
    """
    print("      Funcions 2")
    print("====================")
    print("1. Comptar majúscules i minúscules")
    print("2. Any de traspàs")
    print("3. Dies del mes")
    print("4. Número perfecte")
    print("5. Números perfectes fins a 10000  (repte)")
    print("0. Sortir")


def main():
    """
    Funció principal: mostra el menú, demana les dades,
    crida les funcions i mostra els resultats.

    No té Doctest perquè depèn de l'entrada de l'usuari (input).
    """
    opcio = -1
    while opcio != 0:
        mostrar_menu()
        opcio = introduir_int_segur("Escull una opció: ", 0, 5)

        if opcio == 1:
            text = input("Escriu un text: ")
            resultat = comptar_majuscules_minuscules(text)
            print("Majúscules:", resultat[0])
            print("Minúscules:", resultat[1])
        elif opcio == 2:
            a = introduir_int_segur("Any: ", 1)
            if es_any_traspas(a):
                print("L'any", a, "és de traspàs.")
            else:
                print("L'any", a, "no és de traspàs.")
        elif opcio == 3:
            mes = introduir_int_segur("Mes (1-12): ", 1, 12)
            a = introduir_int_segur("Any: ", 1)
            print("El mes", mes, "de", a, "té", comptar_dies_mes(mes, a), "dies.")
        elif opcio == 4:
            numero = introduir_int_segur("Número: ", 1)
            if es_num_perfecte(numero):
                print("El", numero, "és un número perfecte.")
            else:
                print("El", numero, "no és un número perfecte.")
        elif opcio == 5:
            print("Números perfectes fins a 10000:")
            for n in range(1, 10001):
                if es_num_perfecte(n):
                    print(n)
        elif opcio == 0:
            print("Fins aviat!")
        print()


if __name__ == "__main__":
    main()
