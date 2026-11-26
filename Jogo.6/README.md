# 📚 Catálogo de Livros e Autores em Python

Um script em Python desenvolvido para rodar no terminal e praticar estruturas de dados fundamentais da linguagem. Este projeto faz parte dos meus estudos práticos de lógica de programação em Python, focando na organização de informações estruturadas com **tuplas**, **dicionários** e **conjuntos (`set`)**, além de iteração com `for` e consultas com `in`.

---

## 🚀 Funcionalidades

* **Cadastro Estruturado de Livros:** Agrupa os metadados de cada obra (autor, gênero e ano de publicação) em tuplas e os associa ao título do livro dentro de um dicionário (`my_books`).
* **Adição Dinâmica de Novos Registros:** Insere novas entradas no dicionário em tempo de execução, como `my_books["Fahrenheit 451"] = ("Ray Bradbury", "Dystopian", 1953)`.
* **Extração de Autores Únicos:** Percorre os livros cadastrados, acessa o nome do autor na tupla e reúne os autores sem duplicidade usando um conjunto (`set`).
* **Verificação de Autor no Catálogo:** Testa de forma direta se um autor específico consta no conjunto de autores extraídos (`"Ray Bradbury" in my_books_authors`) e exibe uma mensagem condicional.

---

## 🛠️ Tecnologias e Bibliotecas Utilizadas

O projeto utiliza recursos nativos do Python sem dependência de bibliotecas externas:

* **Python 3.x:** Linguagem base utilizada para criar e manipular tuplas, dicionários, conjuntos, laços de repetição e estruturas condicionais.
* **Função Nativa `print()` com f-strings:** Utilizada para exibir o estado do dicionário, os detalhes de um livro específico, o conjunto de autores e a confirmação condicional no terminal.

---

## 💡 Conceitos Praticados e Guia Técnico

### 1. Tuplas (`tuple`) para Dados Fixos do Livro
Cada livro possui um conjunto ordenado de informações que não precisa ser alterado individualmente após o cadastro:
* **Agrupamento Posicional:** Com `hamlet_info = ("William Shakespeare", "Tragedy", 1603)`, autor, gênero e ano ficam reunidos em uma estrutura imutável e leve.
* **Acesso por Índice:** Ao extrair o autor no loop com `author = book_info[0]`, o código lê diretamente a primeira posição da tupla (índice `0`).

### 2. Dicionários (`dict`) para Mapear Título e Informações
O dicionário `my_books` conecta o nome de cada obra aos seus dados completos:
* **Chave (`Título`) → Valor (`Tupla`):** Estrutura como `"Hamlet": hamlet_info` permite consultar rapidamente os dados de um livro específico usando `my_books['Fahrenheit 451']`.
* **Inserção por Chave:** Atribuir um valor a uma nova chave com `my_books["Fahrenheit 451"] = (...)` adiciona o item ao dicionário sem precisar recriar a estrutura.

### 3. Conjuntos (`set`) e Operador `in` para Evitar Duplicatas
Quando o mesmo autor escreve mais de um livro (como `"Ray Bradbury"` em *The Martian Chronicles* e *Fahrenheit 451*), o uso de `set()` evita repetições:
* **Eliminação Automática de Duplicados:** Ao executar `my_books_authors.add(author)` dentro do `for book in my_books:`, valores repetidos são ignorados automaticamente pelo conjunto.
* **Consulta de Pertinência:** A expressão `is_my_author = "Ray Bradbury" in my_books_authors` retorna um booleano (`True` ou `False`), alimentando o `if is_my_author:` para decidir a mensagem final.

---

## 📝 Notas de Estudo: Listas, Dicionários e Conjuntos

Durante o desenvolvimento deste projeto, documentei e pratiquei alguns conceitos fundamentais da linguagem. Abaixo está o resumo técnico e o meu guia de anotações sobre manipulação de listas:

* `tuple = ("Sábado", "21:00", "Aniversário")` — **Tuplas** não permitem atualizar, adicionar ou remover elementos.
  * **Diferente de listas:** `dias = ["Sábado", "Domingo"]` → `dias[0] = "Sexta"` (atualiza o item pelo índice).
* `scores = [("Mia", 75), ("Lee", 90)]` — **Listas de tuplas** também são válidas.
  * **Acesso por índice:** `print(scores[0])` retorna a primeira tupla.
* `ticket = {"seat no.": 25}` — **Dicionários** podem ser modificados.
  * **Adicionando chave:** `ticket["window"] = True` → `ticket = {"seat no.": 25, "window": True}`.
  * **Atualizando chave:** `ticket["window"] = False` → `ticket = {"seat no.": 25, "window": False}`.
  * **Verificando chave:** `print("seat no." in ticket)` retorna `True` ou `False`.
  * **Percorrendo no laço:** `for i in ticket`, `print(i)` mostra a chave e `print(ticket[i])` mostra a informação da chave.
  * **Acessando valor:** `ingresso = ticket["seat no."]`.
* `diferença = ticket.difference(old_ticket)` — **Diferença (em conjuntos):** mostra o que existe no primeiro conjunto e não existe no segundo.
* `interseção = ticket.intersection(old_ticket)` — **Interseção (em conjuntos):** mostra o que há em comum entre os dois.
* `união = ticket.union(old_ticket)` — **União (em conjuntos):** junta os dois sem repetir elementos.
* `print(set(dias))` — **Removendo duplicatas:** elimina os valores repetidos de uma lista ao convertê-la para `set`.
* **Remoção de itens:** `.remove()` / `.pop()` em listas ou conjuntos, ou `del` em dicionários ou listas.

---

## 📥 Como Executar o Projeto

Certifique-se de ter o Python instalado em sua máquina. Siga os passos abaixo:

1. Clone este repositório ou faça o download do arquivo `bibliotecaSimples.py`:
   ```bash
   git clone [https://github.com/JuanesPablo/Programas-Python.git]

2. Navegue até a pasta do projeto pelo terminal:
   ```bash
   cd Programas-Python

3. Execute o script Python (substitua pelo nome exato do seu arquivo, por exemplo):
    ```bash
   python bibliotecaSimples.py