# 🍽️ Sistema de Pedido de Comidas em Python

Um aplicativo interativo de pedido de comidas desenvolvido para rodar diretamente no terminal. Este projeto faz parte dos meus estudos práticos de lógica de programação em Python, avançando para o uso de dicionários aninhados com listas, tratamento avançado de strings com normalização de acentos (`unicodedata`), comparação flexível de entradas do usuário e validações numéricas mais refinadas.

---

## 🚀 Funcionalidades

* **Seleção de Culinária Dinâmica:** Apresenta as categorias disponíveis diretamente a partir das chaves do cardápio (`Italiana`, `Indiana`, `Japonesa`), garantindo que o menu reflita automaticamente o dicionário configurado no código.
* **Listagem de Pratos por Categoria:** Ao escolher um tipo de cozinha, o programa exibe todos os pratos disponíveis daquela categoria antes de solicitar o pedido.
* **Busca Inteligente sem Sensibilidade a Acentos ou Maiúsculas (`sem_acento`):** Permite que o usuário digite o nome do prato sem acento ou com letras misturadas (por exemplo, `"macarrao a bolonhesa"` ou `"lamen"`), mas salva e exibe o pedido final com a grafia original do cardápio (`"Macarrão à Bolonhesa"` ou `"Lámen"`).
* **Padronização e Limpeza de Entradas (`.capitalize()`, `.strip()` e `.lower()`):** Aplica `.capitalize()` ao escolher o tipo de comida para padronizar a primeira letra, `.strip()` para remover espaços extras nas bordas da digitação e `.lower()` para converter letras em minúsculas na comparação.
* **Validação de Quantidade:** Verifica se a quantidade informada é um número inteiro válido e maior que zero (`.isdigit()` e `int(qtd_texto) == 0`), evitando entradas vazias, letras ou zero.
* **Fluxo Contínuo de Atendimento:** Permite realizar novos pedidos em sequência ou encerrar o programa com segurança utilizando opções numéricas validadas (`1` para continuar, `2` para encerrar).

---

## 🛠️ Tecnologias e Bibliotecas Utilizadas

O projeto utiliza recursos nativos da linguagem Python para manipulação de texto, estruturas de dados e controle de fluxo:

* **Python 3.x:** Linguagem base utilizada para estruturar a lógica do sistema, funções, laços de repetição e validações.
* **Módulo `unicodedata`:** Empregado na função `sem_acento()` para normalizar caracteres acentuados no padrão de decomposição (`"NFD"`), separando a letra base do sinal gráfico e filtrando marcas diacríticas (`unicodedata.category(c) != "Mn"`) para permitir comparações de texto mais tolerantes.

---

## 💡 Conceitos Praticados e Guia Técnico

### 1. Estrutura de Dados com Dicionário + Listas (`cardapio`)
O cardápio combina um **dicionário (`dict`)** para agrupar as categorias culinárias com **listas (`list`)** contendo os pratos de cada categoria:
* **Chaves e Valores:** Cada chave (`"Italiana"`, `"Indiana"`, `"Japonesa"`) aponta para uma lista de strings com os respectivos pratos, facilitando consultar `tipo_comida in cardapio` e acessar `menu_atual = cardapio[tipo_comida]`.
* **Formatação Dinâmica do Menu:** Com `introducao = ", ".join(cardapio.keys())`, as chaves do dicionário são unidas em uma única string legível sem precisar reescrever o texto do menu manualmente.

### 2. Normalização de Strings e Preservação do Dado Original (`sem_acento`)
Para melhorar a experiência de quem digita no terminal sem perder a qualidade da exibição final:
* **Formatação e Limpeza com `.capitalize()`, `.strip()` e `.lower()`:** No menu de categorias, `.capitalize()` em `tipo_comida` deixa a inicial maiúscula; na busca do prato, `.strip()` em `input("Qual comida: ").strip()` tira espaços acidentais antes ou depois do texto; e `.lower()` dentro de `sem_acento()` unifica tudo em minúsculas antes da comparação.
* **Decomposição e Filtro de Acentos:** A função `sem_acento(texto)` aplica `unicodedata.normalize("NFD", texto)` e reconstrói a string ignorando caracteres da categoria `"Mn"` (marcas combinadas/acentos), finalizando com `.lower()`.
* **Comparação vs. Exibição:** Durante a busca, `if sem_acento(prato) == entra_nome:` compara versões normalizadas, mas atribui `prato_escolhido = prato` para manter o nome original formatado no resumo do pedido.

### 3. Controle de Fluxo com `while`, `for` e `continue`
* **Laços Aninhados (`while True`):** Organizam as etapas do atendimento (escolha da culinária, escolha do prato e quantidade, e decisão de continuar ou encerrar), interrompendo cada etapa com `break` apenas quando os dados são válidos.
* **Iteração com `for` e `continue`:** O `for prato in menu_atual:` percorre os pratos disponíveis para validar a escolha, enquanto o `continue` reinicia imediatamente a rodada do laço interno quando ocorre uma entrada inválida ou quantidade igual a zero.

---

## 📥 Como Executar o Projeto

Certifique-se de ter o Python instalado em sua máquina. Siga os passos abaixo:

1. Clone este repositório ou faça o download do arquivo `sistemaOrdemComida.py`:
   ```bash
   git clone [https://github.com/JuanesPablo/Programas-Python.git]

2. Navegue até a pasta do projeto pelo terminal:
   ```bash
   cd Programas-Python

3. Execute o script Python (substitua pelo nome exato do seu arquivo, por exemplo):
    ```bash
   python sistemaOrdemComida.py