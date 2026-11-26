import unicodedata #biblioteca que lida com caracteres acentuados e especiais

def sem_acento(texto):
  normalizado = unicodedata.normalize("NFD", texto) #separa letra do acento
  return "".join(c for c in normalizado if unicodedata.category(c) != "Mn").lower() #remove os acentos e deixa tudo minusculo

cardapio = {"Italiana": ["Macarrão à Bolonhesa", "Pizza de Pepperoni", "Pizza de Marguerita", "Lasanha"],
            "Indiana": ["Pani Puri", "Chutney", "Samosa", "Naan"],
            "Japonesa": ["Sushi", "Temaki", "Yakissoba", "Lámen"]}

print("Bem-vindo! Ao sistema de Pedido de Comidas!\n")

introducao = ", ".join(cardapio.keys()) #mostra as opções do dicionário, junta todos num único texto separado por vírgula e espaço

while True:
    while True:
        tipo_comida = input(f"Qual comida gostaria?\nTemos: {introducao}\n").capitalize() #deixa a primeira maiuscula
        if tipo_comida in cardapio:
          break
        else:
          print("Não servimos esse tipo de prato, escolha novamente, por favor.\n")  
    menu_atual = cardapio[tipo_comida] #já selecionda a opção do usuario
    print(f"Pratos disponíveis - {tipo_comida}:")
    for prato in menu_atual:
      print(f"- {prato}")

    while True:
        entra_nome = sem_acento(input("Qual comida: ").strip())
        prato_escolhido = ""
        for prato in menu_atual:
          if sem_acento(prato) == entra_nome:
            prato_escolhido = prato #salva com o nome original
            break
        if prato_escolhido == "":
          print("Escolha um prato disponível")
          continue
        qtd_texto = input("Quantos pratos: ") 
        if not qtd_texto.isdigit() or int(qtd_texto) == 0: #valida se for numero e não zero
          print("Digite um valor válido, maior que zero.")
          continue
        entra_quantidade = int(qtd_texto) 
        break
    print(f"Pedido confirmado: {entra_quantidade}x {prato_escolhido}")
    while True:
        continuar = input("Você gostaria de fazer mais um pedido? (1 para escolher, 2 para encerrar): ")
        if not continuar.isdigit():
          print("Entre apenas com números")
          continue
        numero = int(continuar)
        if numero < 1 or numero > 2:
          print("Por favor, selecione uma opção válida!")
          continue
        if numero == 2:
          print("Encerrando o atendimento, volte sempre!")
          encerrar = True
        else:
          encerrar = False  
        break
    if encerrar:
      break
