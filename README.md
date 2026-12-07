# Calculadora de Matrizes

Programa em Python (sem bibliotecas externas) com menu pelo teclado para:

1. Soma de matrizes
2. Multiplicação de matriz por escalar
3. Multiplicação entre matrizes
4. Transposta
5. Inversa (Gauss-Jordan)
6. Resolução de sistemas lineares com classificação em **SPD**, **SPI** ou **SI**

## Como executar

```bash
python3 calculadora.py
```

Escolha a operação pelo número no menu e digite as dimensões e os valores pedidos.
São aceitos inteiros, decimais (`1.5` ou `1,5`) e frações (`3/4`). Os cálculos usam frações exatas, então não há erro de arredondamento.

## Sistemas lineares

Informe o número de equações e de incógnitas, depois os coeficientes e o termo independente de cada equação.
O programa escalona a matriz aumentada e compara os postos:

- posto(A) ≠ posto(A|b) → **SI**: Sistema Impossível
- posto(A) = posto(A|b) = nº de incógnitas → **SPD**: Sistema Possível e Determinado (mostra a solução)
- posto(A) = posto(A|b) < nº de incógnitas → **SPI**: Sistema Possível e Indeterminado (mostra as variáveis livres e a solução geral)
