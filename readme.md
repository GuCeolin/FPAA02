# FPAA02 - Algoritmo MaxMin Select

## Sobre o Projeto

Este projeto foi desenvolvido como parte da disciplina de **Fundamentos
de Projeto e Análise de Algoritmos**. O objetivo é implementar o
algoritmo MaxMin Select em Python, que encontra simultaneamente o menor
e o maior elemento de uma sequência, utilizando uma abordagem de
**dividir para conquistar**.

O repositório contém o código-fonte da implementação e um relatório
técnico detalhado sobre as complexidades do algoritmo.

## O Algoritmo MaxMin Select

O algoritmo MaxMin Select é um método eficiente para encontrar o mínimo
e o máximo de um conjunto de elementos, reduzindo o número total de
comparações em relação à abordagem ingênua.

A ideia principal é dividir o problema em subproblemas menores, resolver
esses subproblemas recursivamente e então combinar os resultados para
obter o mínimo e o máximo globais. Essa técnica reduz o número de
comparações para aproximadamente **3n/2 - 2**, ao invés das **2n - 2**
da abordagem tradicional.

## Ambiente virtual

### Passo 1: Criar e ativar o ambiente virtual

É recomendável usar um ambiente virtual para gerenciar suas
dependências. Siga os passos abaixo para configurar um ambiente virtual:

1.  Crie um ambiente virtual usando o seguinte comando:
    `bash     python3 -m venv .venv`

2.  Ative o ambiente virtual:

    -   No macOS e Linux: `bash      source .venv/bin/activate`
    -   No Windows: `bash      .venv\Scripts\activate`

### Passo 2: Executar o script

Após ativar o ambiente virtual, execute o script principal:

``` bash
python main.py
```

## Versão do Python

Este projeto foi desenvolvido na versão **3.13.0** do Python e **não
exige a instalação de nenhuma dependência adicional**.

## Explicação do Código (main.py)

O arquivo `main.py` contém a implementação da função principal do
algoritmo.

### Função `find_min_max(arr, low, high)`

Esta função implementa a lógica recursiva do algoritmo. Sua estrutura é:

-   **Definição da Função:** Recebe uma lista `arr` e os índices `low` e
    `high` que definem o subarray. Retorna uma tupla
    `(min_element,     max_element)`.
-   **Casos Base (Conquer):**
    -   Se `low == high`, há apenas um elemento (mínimo e máximo).
    -   Se `high == low + 1`, há dois elementos, e uma única comparação
        define o mínimo e o máximo.
-   **Passo Recursivo (Divide):**\
    Divide o problema ao calcular o índice do meio
    `mid = (low + high) //     2`, chamando a função recursivamente para
    as duas metades.
-   **Combinação (Combine):**\
    O mínimo global é o menor entre os mínimos das duas metades, e o
    máximo global é o maior entre os máximos das duas metades.

No bloco principal (`if __name__ == "__main__":`), o usuário insere uma
lista de números, que é processada e passada para a função. O resultado
final exibe o menor e o maior elemento da lista.

## Relatório Técnico

### Análise da Complexidade Assintótica

#### 1. Contagem de Operações

-   Caso base:
    -   Para `n = 1`, são **0 comparações**.
    -   Para `n = 2`, é realizada **1 comparação**.
-   Caso geral (`n > 2`):
    -   O problema é dividido em dois subproblemas de tamanho `n/2`.
    -   A combinação exige **2 comparações** (uma para o mínimo e outra
        para o máximo).
-   Relação de recorrência: \\( C(n) = 2C(n/2) + 2 \\)
-   Resolvendo a recorrência: \\( C(n)
    `\approx `{=tex}`\frac{3n}{2}`{=tex} - 2 \\)
-   Portanto, a **complexidade de tempo é O(n)**.

#### 2. Análise pelo Teorema Mestre

A recorrência é: \\( T(n) = 2T(n/2) + O(1) \\)

-   **a = 2**, **b = 2**, **f(n) = O(1)**\
-   \\( p = `\log`{=tex}\_b a = `\log`{=tex}\_2 2 = 1 \\)\
-   Como \\( f(n) = O(1) = O(n\^0) \\) é polinomialmente menor que \\(
    n\^p = n\^1 \\), estamos no **Caso 1 do Teorema Mestre**.

Portanto: \\( T(n) = `\Theta`{=tex}(n) \\)

## Exemplo de Saída da Execução

Ao executar `python main.py`, o usuário pode digitar, por exemplo:

    Enter a list of numbers separated by spaces: 10 5 25 1 30 8 42 15 7

O programa exibirá:

    Minimum element is: 1
    Maximum element is: 42
