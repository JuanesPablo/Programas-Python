# ⚔️ Calculadora de Dano e Tabela de Armas em Python

Um script em Python desenvolvido para rodar no terminal e demonstrar como integrar um **pacote externo (de terceiros)** a um projeto próprio. Este programa faz parte dos meus estudos práticos de lógica de programação em Python, reunindo cálculos matemáticos com `math`, manipulação de listas aninhadas e formatação visual de tabelas no console com `tabulate`.

---

## 🚀 Funcionalidades

* **Cálculo de Ataque Poderoso (`Power Attack`):** Percorre uma lista de armas com seus respectivos danos base e calcula o poder de ataque elevando o dano ao quadrado com `math.pow(damage, 2)`.
* **Consolidação dos Resultados:** Armazena o nome da arma, o dano base e o valor calculado em uma nova lista (`results`) para estruturar as linhas da exibição.
* **Formatação em Tabela no Terminal:** Utiliza a função `tabulate(results, headers)` para transformar os dados em uma tabela organizada com cabeçalhos (`Weapon`, `Damage`, `Power Attack`) e exibir tudo com `print(output)`.

---

## 🛠️ Tecnologias e Bibliotecas Utilizadas

O projeto combina a biblioteca padrão do Python com um pacote externo instalado via `pip`:

* **Python 3.x:** Linguagem base utilizada para estruturar o laço `for`, listas, variáveis e saída no terminal.
* **Módulo `math` (Biblioteca Padrão):** Utilizado com `math.pow(damage, 2)` para calcular o quadrado do valor de dano de cada arma.
* **Pacote Externo `tabulate` (Terceiros):** Biblioteca externa importada via `from tabulate import tabulate` para formatar listas de dados em tabelas legíveis no terminal.

---

## 💡 Conceitos Praticados e Guia Técnico

### 1. Importação e Uso de Pacote Externo (`tabulate`)
Em vez de programar manualmente o alinhamento de colunas, bordas e espaços no terminal, o script reaproveita um pacote de terceiros:
* **Importação Específica:** Com `from tabulate import tabulate`, apenas a função necessária é trazida para o código, deixando a chamada `tabulate(results, headers)` limpa e direta.
* **Por que apenas `pip install tabulate` nem sempre resolveu?** Quando há mais de um ambiente ou executável do Python na máquina, rodar `pip install` solto pode instalar o pacote em um ambiente diferente daquele usado pelo comando `py` na execução do script, gerando `ModuleNotFoundError`.
* **Por que usar `py -m pip install tabulate`?** Executar o `pip` como módulo (`-m pip`) vincula a instalação diretamente ao mesmo interpretador Python chamado por `py`, garantindo que o pacote fique disponível no ambiente correto de execução.

### 2. Listas Aninhadas e Construção de Dados (`weapons` e `results`)
* **Estrutura de Entrada (`weapons`):** Cada item da lista `[["Sword", 5], ["Axe", 7], ["Wand", 4]]` é uma sublista contendo o nome da arma no índice `0` e o dano base no índice `1`.
* **Montagem da Saída (`results`):** Durante o loop `for weapon in weapons:`, o código extrai `name = weapon[0]` e `damage = weapon[1]`, calcula `power_attack` e adiciona uma nova linha completa com `results.append([name, damage, power_attack])`.

### 3. Cálculo com `math.pow()` e Cabeçalhos da Tabela (`headers`)
* **Potenciação com `math.pow`:** A função `math.pow(damage, 2)` calcula `damage²` (retornando valor em ponto flutuante), permitindo comparar facilmente o dano base com o ataque potencializado de cada arma.
* **Organização Visual (`headers`):** Definir `headers = ["Weapon", "Damage", "Power Attack"]` separa claramente os rótulos das colunas dos dados gerados em `results`.

---

## 📐 Referência Rápida: Comandos Úteis do Módulo `math`

Anotações de apoio com funções e constantes do `import math` que costumam ser muito úteis em cálculos e lógica em Python:

* **`math.pow(x, y)`:** Eleva `x` à potência `y` e retorna `float` (ex.: `math.pow(7, 2)` → `49.0`).
* **`math.sqrt(x)`:** Calcula a raiz quadrada de `x` (ex.: `math.sqrt(49)` → `7.0`).
* **`math.ceil(x)`:** Arredonda `x` **para cima**, para o menor inteiro maior ou igual a `x` (ex.: `math.ceil(4.2)` → `5`).
* **`math.floor(x)`:** Arredonda `x` **para baixo**, para o maior inteiro menor ou igual a `x` (ex.: `math.floor(4.8)` → `4`).
* **`math.trunc(x)`:** Remove a parte decimal de `x`, mantendo apenas a parte inteira (ex.: `math.trunc(4.9)` → `4`).
* **`math.pi`:** Constante matemática de Pi (`3.141592653589793...`), útil para cálculos geométricos ou circulares.

---

## 📊 Referência Rápida: Comandos Úteis do Módulo `statistics`

Para calcular médias e resumos numéricos em listas ou sequências numéricas usando a biblioteca padrão (`import statistics`):

* **`statistics.mean(dados)`:** Calcula a **média aritmética** (equivalente ao `AVG` em SQL/análise de dados; ex.: `statistics.mean([5, 7, 4])` → `5.333...`).
* **`statistics.fmean(dados)`:** Calcula a média em ponto flutuante (`float`) de forma rápida (ex.: `statistics.fmean([5, 7, 4])` → `5.333333333333333`).
* **`statistics.median(dados)`:** Encontra a **mediana** (o valor do meio quando os dados são ordenados; ex.: `statistics.median([4, 5, 7])` → `5`).
* **`statistics.mode(dados)`:** Encontra a **moda** (o valor que aparece com mais frequência; ex.: `statistics.mode([5, 7, 5, 4])` → `5`).
* **`statistics.pstdev(dados)` / `statistics.stdev(dados)`:** Calculam o **desvio padrão** populacional (`pstdev`) ou amostral (`stdev`) para medir o quanto os valores variam em relação à média.

---

## 📥 Como Executar o Projeto

Certifique-se de ter o Python instalado em sua máquina. Siga os passos abaixo:

1. Clone este repositório ou faça o download do arquivo `calculadoraDeDano.py`:
   ```bash
   git clone [https://github.com/JuanesPablo/Programas-Python.git]

2. Navegue até a pasta do projeto pelo terminal:
   ```bash
   cd Programas-Python

3. Instale a dependência externa no mesmo interpretador usado para rodar o script:
   ```bash
   py -m pip install tabulate

4. Execute o script Python (substitua pelo nome exato do seu arquivo, por exemplo):
    ```bash
   python calculadoraDeDano.py