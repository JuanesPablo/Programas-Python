# 🐍 Projetos Práticos em Python (CLI)

Bem-vindo ao meu repositório de projetos desenvolvidos em Python! 

Este espaço foi criado para documentar e organizar minha evolução prática na linguagem, aplicando conceitos fundamentais de lógica de programação, manipulação de estruturas de dados, controle de fluxo, validações de entrada e modularização de código através de aplicações interativas no terminal (CLI).

---

## 📂 Projetos no Repositório

Abaixo estão os programas desenvolvidos até o momento. Cada pasta contém seu próprio código-fonte e documentação detalhada com cheatsheets dos conceitos aprendidos:

| Projeto | Descrição | Principais Conceitos Aplicados |
| :--- | :--- | :--- |
| 🪨 **[Jogo.1 — Pedra, Papel e Tesoura](./Jogo.1)** | Jogo interativo melhor de 3 contra o computador com placar dinâmico. | Módulo `random`, loops de repetição (`while`), estruturas condicionais (`if/elif/else`), tratamento de strings (`.strip()`, `.lower()`). |
| 📝 **[Jogo.2 — Lista de Afazeres](./Jogo.2)** | Gerenciador de tarefas interativo com suporte para adicionar, remover e reordenar itens. | Manipulação avançada de listas (`append`, `pop`, `insert`), funções customizadas (`def`), validações com `.isdigit()` e ajuste de índices. |
| 🧮 **[Jogo.3 — Calculadora Simples](./Jogo.3)** | Calculadora modular para operações básicas com proteção contra divisão por zero. | Modularização com funções (`def`), chamadas recursivas controladas, validações numéricas e sanitização de texto (`.strip()`, `.lower()`). |
| 🃏 **[Jogo.4 — Simulador de Baralho](./Jogo.4)** | Simulador interativo de baralho de 52 cartas com arte ASCII e três modos de visualização. | Módulos `random`, `os` e `time`, tuplas e loops `for` aninhados, fatiamento de listas (*slicing*), alinhamento (`.ljust()`, `.rjust()`). |
| 🍽️ **[Jogo.5 — Sistema de Pedido de Comidas](./Jogo.5)** | Sistema de pedidos por culinária e prato com busca tolerante a acentos e preservação da grafia original. | Dicionários com listas, normalização de strings com `unicodedata` (`NFD` e categoria `Mn`), `.capitalize()`, `.strip()`, `.lower()` e validação numérica. |
| 📚 **[Jogo.6 — Catálogo de Livros e Autores](./Jogo.6)** | Catálogo de obras e autores para praticar estruturação de dados, busca e remoção de duplicatas. | Tuplas (`tuple`), dicionários (`dict`), conjuntos (`set`), laços `for`, operador `in` e operações de comparação/remoção de itens. |
| ⚔️ **[Jogo.7 — Calculadora de Dano](./Jogo.7)** | Calculadora de poder de ataque por arma com exibição formatada em tabela no terminal. | Módulo `math` (`math.pow`), listas aninhadas, pacote externo `tabulate` e gerenciamento de ambiente com `py -m pip`. |

---

## 💡 Principais Aprendizados e Conceitos Praticados

Ao longo do desenvolvimento destes projetos, consolidei o uso das seguintes ferramentas e técnicas nativas e externas do Python:

- **Estruturas de Dados:** Manipulação de listas (`.append()`, `.insert()`, `.pop()`, `.remove()`, `.extend()`, *slicing*), tuplas (`tuple`), dicionários (`dict`) e conjuntos (`set`) para evitar duplicatas e mapear informações.
- **Tratamento e Normalização de Strings:** Sanitização e padronização de entradas usando `.strip()`, `.lower()`, `.capitalize()`, `.isdigit()`, `.ljust()`, `.rjust()` e decomposição de acentos com `unicodedata`.
- **Controle de Fluxo e Validação:** Laços de repetição (`while True`, `for` aninhados) combinados com `break`, `continue` e verificações de intervalo/tipo para prevenir entradas inválidas ou erros como divisão por zero.
- **Modularização e Bibliotecas:** Organização de código em funções reaproveitáveis (`def`), uso de módulos nativos (`random`, `os`, `time`, `math`, `unicodedata`) e instalação/importação de pacotes de terceiros (`tabulate`) alinhada ao interpretador via `py -m pip`.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **Git & GitHub**

---

## 🔄 Próximos Passos

Este repositório está em constante atualização! Conforme eu avançar nos meus estudos em Python, novos projetos, utilitários e jogos de terminal serão adicionados aqui.

---
*Desenvolvido por [Juan Pablo](https://github.com/JuanesPablo)*
