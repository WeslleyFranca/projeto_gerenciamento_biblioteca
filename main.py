biblioteca = []
def cadastrar_livros(biblio):
  titulo = input("Digite o Título do Livro: ")
  livro_encontrado = False
  for i in biblio:
    if i.get("titulo") == titulo:
      print("Livro ja cadastrado!")
      livro_encontrado = True
      break
  if not livro_encontrado:
    autor = input("Digite o nome do autor: ")
    ano = input("Digite o ano de lançamento: ")
    situação = "disponível"

    livros = {
      "titulo": titulo,
      "autor": autor,
      "ano": ano,
      "situacao": situação
    }
    biblioteca.append(livros)
    print("Livro cadastrado com sucesso!")

  return biblioteca

def listar_livros(biblioteca):
  if biblioteca:
    for i in biblioteca:
      print(f"livro:")
      print(f"{i.get("titulo")}\n" f"Autor(a): {i.get("autor")}\n" f"Ano de lançamento: {i.get("ano")}\n" f"Situação: {i.get("situacao")}")
  else:
    print("Não há livros cadastrados!") 
  return biblioteca 

def buscar_titulo(biblioteca):
  if biblioteca:
    titulo = input("Digite o título do livro: ")

    livro_encontrado = False
    for i in biblioteca:
      if titulo in i.get("titulo"):
        print("Livro cadastrado na biblioteca!")
        livro_encontrado = True
        break
    if not livro_encontrado:
      print("Livro não cadastrado!")      
  else:
    print("Não há livros cadastrados!")

  return biblioteca

def pegar_emprestado(biblioteca):
  if biblioteca:
    titulo = input("Digite o título do livro que deseja pegar emprestado: ")

    livro_encontrado = False

    for i in biblioteca:
      if i.get("titulo") == titulo:
        livro_encontrado = True
        if i.get("situacao") == "disponível":
          print("O livro está disponível! Pode pegar... ")
          i["situacao"] = "indisponível"
        else:
          print("O livro não está disponível!")
        break
    if not livro_encontrado:
      print("Livro não cadastrado.")
  else:
    print("Não há livros cadastrados!")

  return biblioteca
  
def devolver_livro(biblioteca):
  if biblioteca:
    titulo = input("Digite o título do livro que deseja pegar devolver: ")

    livro_encontrado = False

    for i in biblioteca:
      if i.get("titulo") == titulo:
        livro_encontrado = True
        if i.get("situacao") == "indisponível":
          print("Livro devolvido com sucesso! Obrigado.")
          i["situacao"] = "disponível"
        else:
          print("Este livro não está emprestado")
          break
    if not livro_encontrado:
      print("Livro não cadastrado para devolução.")
  else:
    print("Não há livros cadastrados!")

  return biblioteca

while True:
  print("===Biblioteca de Livros===")
  print("1 - Cadastrar livro ")
  print("2 - Listar livros cadastrados ")
  print("3 - Buscar livro por Título ")
  print("4 - Pegar um livro emprestado ")
  print("5 - Fazer devolução de livro ")
  print("6 - Encerrar o programa. ")

  opcao = input("Escolha uma opção: ")

  if opcao == "1":
    cadastrar_livros(biblioteca)
  elif opcao == "2":
    listar_livros(biblioteca)
  elif opcao == "3":
    buscar_titulo(biblioteca)
  elif opcao == "4":
    pegar_emprestado(biblioteca)
  elif opcao == "5":
    devolver_livro(biblioteca)
  elif opcao == "6":
    print("Encerrando o sistema...")
    break
  else:
    print("Opção inválida, tente novamente.")
