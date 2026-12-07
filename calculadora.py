from fractions import Fraction


def ler_numero(msg):
    while True:
        try:
            return Fraction(input(msg).strip().replace(",", "."))
        except (ValueError, ZeroDivisionError):
            print("Valor inválido, tente de novo (ex: 2, -1.5, 3/4).")


def ler_inteiro(msg):
    while True:
        try:
            n = int(input(msg))
            if n > 0:
                return n
        except ValueError:
            pass
        print("Digite um inteiro positivo.")


def ler_matriz(nome, linhas=None, colunas=None):
    print(f"\nMatriz {nome}")
    if linhas is None:
        linhas = ler_inteiro("  Número de linhas: ")
    if colunas is None:
        colunas = ler_inteiro("  Número de colunas: ")
    return [[ler_numero(f"  {nome}[{i + 1}][{j + 1}] = ") for j in range(colunas)]
            for i in range(linhas)]


def fmt(x):
    return str(x)


def mostrar(m, titulo="Resultado"):
    print(f"\n{titulo}:")
    largura = max(len(fmt(x)) for linha in m for x in linha)
    for linha in m:
        print("  [ " + "  ".join(fmt(x).rjust(largura) for x in linha) + " ]")


def soma(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def escalar(k, a):
    return [[k * x for x in linha] for linha in a]


def multiplicar(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transposta(a):
    return [[a[i][j] for i in range(len(a))] for j in range(len(a[0]))]


def escalonar(m, ncols):
    """Gauss-Jordan sobre as primeiras ncols colunas. Retorna (matriz, colunas pivô)."""
    m = [linha[:] for linha in m]
    pivos = []
    lin = 0
    for col in range(ncols):
        p = next((i for i in range(lin, len(m)) if m[i][col] != 0), None)
        if p is None:
            continue
        m[lin], m[p] = m[p], m[lin]
        piv = m[lin][col]
        m[lin] = [x / piv for x in m[lin]]
        for i in range(len(m)):
            if i != lin and m[i][col] != 0:
                f = m[i][col]
                m[i] = [x - f * y for x, y in zip(m[i], m[lin])]
        pivos.append(col)
        lin += 1
    return m, pivos


def inversa(a):
    n = len(a)
    aumentada = [a[i] + [Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    m, pivos = escalonar(aumentada, n)
    if len(pivos) < n:
        return None
    return [linha[n:] for linha in m]


def resolver_sistema(coef, termos):
    n_var = len(coef[0])
    aumentada = [coef[i] + [termos[i]] for i in range(len(coef))]
    m, pivos = escalonar(aumentada, n_var)
    posto_a = len(pivos)
    posto_ab = posto_a + any(all(x == 0 for x in linha[:n_var]) and linha[n_var] != 0
                             for linha in m)
    if posto_a != posto_ab:
        return "SI", None, m
    if posto_a == n_var:
        return "SPD", [m[i][n_var] for i in range(n_var)], m
    return "SPI", pivos, m


def menu_sistema():
    print("\nSistema linear: a11*x1 + a12*x2 + ... = b1")
    eqs = ler_inteiro("Número de equações: ")
    var = ler_inteiro("Número de incógnitas: ")
    coef, termos = [], []
    for i in range(eqs):
        print(f"\nEquação {i + 1}:")
        coef.append([ler_numero(f"  coeficiente de x{j + 1}: ") for j in range(var)])
        termos.append(ler_numero("  termo independente: "))

    tipo, dados, m = resolver_sistema(coef, termos)
    mostrar(m, "Matriz aumentada escalonada")
    if tipo == "SI":
        print("\nClassificação: SI - Sistema Impossível (não tem solução).")
    elif tipo == "SPD":
        print("\nClassificação: SPD - Sistema Possível e Determinado (solução única).")
        for j, x in enumerate(dados):
            print(f"  x{j + 1} = {fmt(x)}")
    else:
        print("\nClassificação: SPI - Sistema Possível e Indeterminado (infinitas soluções).")
        livres = [j for j in range(var) if j not in dados]
        print("  Variáveis livres: " + ", ".join(f"x{j + 1}" for j in livres))
        for i, col in enumerate(dados):
            partes = [fmt(m[i][var])]
            for j in livres:
                if m[i][j] != 0:
                    partes.append(f"{fmt(-m[i][j])}*x{j + 1}")
            print(f"  x{col + 1} = " + " + ".join(partes))


def main():
    opcoes = """
===== CALCULADORA DE MATRIZES =====
1 - Soma de matrizes
2 - Multiplicação por escalar
3 - Multiplicação entre matrizes
4 - Transposta
5 - Inversa
6 - Sistema linear (SPD / SPI / SI)
0 - Sair"""
    while True:
        print(opcoes)
        op = input("Escolha uma opção: ").strip()
        if op == "0":
            print("Até mais!")
            break
        elif op == "1":
            a = ler_matriz("A")
            b = ler_matriz("B", len(a), len(a[0]))
            mostrar(soma(a, b), "A + B")
        elif op == "2":
            a = ler_matriz("A")
            k = ler_numero("\nEscalar k = ")
            mostrar(escalar(k, a), "k * A")
        elif op == "3":
            a = ler_matriz("A")
            print(f"(B precisa ter {len(a[0])} linhas)")
            b = ler_matriz("B", len(a[0]))
            mostrar(multiplicar(a, b), "A * B")
        elif op == "4":
            a = ler_matriz("A")
            mostrar(transposta(a), "Transposta de A")
        elif op == "5":
            n = ler_inteiro("\nOrdem da matriz quadrada: ")
            a = ler_matriz("A", n, n)
            inv = inversa(a)
            if inv is None:
                print("\nA matriz não tem inversa (determinante = 0).")
            else:
                mostrar(inv, "Inversa de A")
        elif op == "6":
            menu_sistema()
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
