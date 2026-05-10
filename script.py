
# trabalho estrutura de dados II - Árvore Binária de Pesquisa para Candidatos

class Node:
   def __init__(self, idade, nome) -> None:
       self.esquerda = None
       self.direita = None
       self.idade = idade
       self.nome = nome

class ArvoreBinaria:
   def __init__(self) -> None:
       self.raiz = None
       self.tamanho = 0

   def inserir(self, idade, nome):
       if self.raiz is None:
           self.raiz = Node(idade, nome)
           self.tamanho = 1
       else:
           self._inserir_recursivo(self.raiz, idade, nome)
           self.tamanho += 1

   def _inserir_recursivo(self, node, idade, nome):
       if idade < node.idade:
           if node.esquerda is None:
               node.esquerda = Node(idade, nome)
           else:
               self._inserir_recursivo(node.esquerda, idade, nome)
       elif idade > node.idade:
           if node.direita is None:
               node.direita = Node(idade, nome)
           else:
               self._inserir_recursivo(node.direita, idade, nome)
       elif idade == node.idade:
           if nome < node.nome:
               if node.esquerda is None:
                   node.esquerda = Node(idade, nome)
               else:
                   self._inserir_recursivo(node.esquerda, idade, nome)
           elif nome >= node.nome:
               if node.direita is None:
                   node.direita = Node(idade, nome)
               else:
                   self._inserir_recursivo(node.direita, idade, nome)

   def em_ordem (self):
       return self._em_ordem(self.raiz)

   def _em_ordem(self, node):
       resultado = []
       if node:
           resultado.append(self._em_ordem(node.esquerda))
           resultado.append(node.nome + " com " + str(node.idade) + " anos")
           resultado.append(self._em_ordem(node.direita))
           return resultado
       #else: return " "

   def pre_ordem(self):
       return self._pre_ordem(self.raiz)

   def _pre_ordem(self, node):
       resultado = []
       if node:
           resultado.append(node.nome + " com " + str(node.idade) + " anos")
           resultado.append(self._pre_ordem(node.esquerda))
           resultado.append(self._pre_ordem(node.direita))
           return resultado
       #else: return " "

   def pos_ordem(self):
       return self._pos_ordem(self.raiz)

   def _pos_ordem(self, node):
       resultado = []
       if node:
           resultado.append(self._pos_ordem(node.esquerda))
           resultado.append(self._pos_ordem(node.direita))
           resultado.append(node.nome + " com " + str(node.idade) + " anos")
           return resultado
       #else: return " "


   def em_largura(self):
       if not self.raiz:
           return []
       resultado = []

       i = 0
       queue = [self.raiz]
       while queue:
           node = queue.pop(0)
           resultado.append("nivel " + str(i) + ": " + node.nome + " com " + str(node.idade) + " anos")
           if node.direita is None:
               return " "
           if node.esquerda is None:
               return " "
           if node.direita:
               queue.append(node.direita)
           if node.esquerda:
               i = i + 1
               queue.append(node.esquerda)
       return resultado

   def inversao(self, raiz):
      if raiz is None:
          return ""
      else:
           raiz.esquerda, raiz.direita = self.inversao(raiz.direita), self.inversao(raiz.esquerda)
           return raiz

   def imprimir(self, raiz):
       resultado = []
       if raiz:
           resultado.append(raiz.nome + " com " + str(raiz.idade) + " anos")
           resultado.append(self.imprimir(raiz.esquerda))
           resultado.append(self.imprimir(raiz.direita))
           return resultado


arvore = ArvoreBinaria()
def inserir_candidato():
   print("Vamos inserir os 10 candidatos a seguir\n")
   nome_candidato1 = str(input("Digite o nome do candidato 1:\n"))
   idade_candidato1 = int(input("Digite a idade do candidato 1:\n"))
   arvore.inserir(idade_candidato1, nome_candidato1)
   nome_candidato2 = str(input("Digite o nome do candidato 2:\n"))
   idade_candidato2 = int(input("Digite a idade do candidato 2:\n"))
   arvore.inserir(idade_candidato2, nome_candidato2)
   nome_candidato3 = str(input("Digite o nome do candidato 3:\n"))
   idade_candidato3 = int(input("Digite a idade do candidato 3:\n"))
   arvore.inserir(idade_candidato3, nome_candidato3)
   nome_candidato4 = str(input("Digite o nome do candidato 4:\n"))
   idade_candidato4 = int(input("Digite a idade do candidato 4:\n"))
   arvore.inserir(idade_candidato4, nome_candidato4)
   nome_candidato5 = str(input("Digite o nome do candidato 5:\n"))
   idade_candidato5 = int(input("Digite a idade do candidato 5:\n"))
   arvore.inserir(idade_candidato5, nome_candidato5)
   nome_candidato6 = str(input("Digite o nome do candidato 6:\n"))
   idade_candidato6 = int(input("Digite a idade do candidato 6:\n"))
   arvore.inserir(idade_candidato6, nome_candidato6)
   nome_candidato7 = str(input("Digite o nome do candidato 7:\n"))
   idade_candidato7 = int(input("Digite a idade do candidato 7:\n"))
   arvore.inserir(idade_candidato7, nome_candidato7)
   nome_candidato8 = str(input("Digite o nome do candidato 8:\n"))
   idade_candidato8 = int(input("Digite a idade do candidato 8:\n"))
   arvore.inserir(idade_candidato8, nome_candidato8)
   nome_candidato9 = str(input("Digite o nome do candidato 9:\n"))
   idade_candidato9 = int(input("Digite a idade do candidato 9:\n"))
   arvore.inserir(idade_candidato9, nome_candidato9)
   nome_candidato10 = str(input("Digite o nome do candidato 10:\n"))
   idade_candidato10 = int(input("Digite a idade do candidato 10:\n"))
   arvore.inserir(idade_candidato10, nome_candidato10)
   menu()

def imprimir_arvore():
   print("Imprimir arvore:")
   print(arvore.imprimir(arvore.raiz))
   print("\n")
   menu()

def tamanho_arvore():
   print("Quantos candidatos tem na árvore?")
   print(str(arvore.tamanho) + "\n")
   menu()

def percurso_em_ordem():
   print("Percurso de em-ordem:")
   print(arvore.em_ordem())
   print("\n")
   menu()

def percurso_pre_ordem():
   print("Percurso de pré-ordem:")
   print(arvore.pre_ordem())
   print("\n")
   menu()

def percurso_pos_ordem():
   print("Percurso de pós-ordem:")
   print(arvore.pos_ordem())
   print("\n")
   menu()

def arvore_inversa():
   print("Árvore inversa:")
   arvore.inversao(arvore.raiz)
   print(arvore.imprimir(arvore.raiz))
   print("\n")
   menu()

def percurso_em_largura():
   print("Percurso de largura:")
   print(arvore.em_largura())
   print("\n")
   menu()

def menu():
   print("Menu de opções, selecione qual você deseja acessar:\n")
   print("Inserir candidato: 1\n")
   print("Imprimir árvore: 2\n")
   print("Percurso em-ordem: 3\n")
   print("Percurso pré-ordem: 4\n")
   print("Percurso pós-ordem: 5\n")
   print("Árvore inversa: 6\n")
   print("Percurso em largura: 7\n")

   opcao_escolhida_menu = str(input("Escolha uma opção: "))

   if opcao_escolhida_menu == "1":
       inserir_candidato()
   elif opcao_escolhida_menu == "2":
       imprimir_arvore()
   elif opcao_escolhida_menu == "3":
       percurso_em_ordem()
   elif opcao_escolhida_menu == "4":
       percurso_pre_ordem()
   elif opcao_escolhida_menu == "5":
       percurso_pos_ordem()
   elif opcao_escolhida_menu == "6":
       arvore_inversa()
   elif opcao_escolhida_menu == "7":
       percurso_em_largura()
   else:
       print("Opção inválida!")

menu()# trabalho estrutura de dados II - Árvore Binária de Pesquisa para Candidatos

class Node:
   def __init__(self, idade, nome) -> None:
       self.esquerda = None
       self.direita = None
       self.idade = idade
       self.nome = nome

class ArvoreBinaria:
   def __init__(self) -> None:
       self.raiz = None
       self.tamanho = 0

   def inserir(self, idade, nome):
       if self.raiz is None:
           self.raiz = Node(idade, nome)
           self.tamanho = 1
       else:
           self._inserir_recursivo(self.raiz, idade, nome)
           self.tamanho += 1

   def _inserir_recursivo(self, node, idade, nome):
       if idade < node.idade:
           if node.esquerda is None:
               node.esquerda = Node(idade, nome)
           else:
               self._inserir_recursivo(node.esquerda, idade, nome)
       elif idade > node.idade:
           if node.direita is None:
               node.direita = Node(idade, nome)
           else:
               self._inserir_recursivo(node.direita, idade, nome)
       elif idade == node.idade:
           if nome < node.nome:
               if node.esquerda is None:
                   node.esquerda = Node(idade, nome)
               else:
                   self._inserir_recursivo(node.esquerda, idade, nome)
           elif nome >= node.nome:
               if node.direita is None:
                   node.direita = Node(idade, nome)
               else:
                   self._inserir_recursivo(node.direita, idade, nome)

   def em_ordem (self):
       return self._em_ordem(self.raiz)

   def _em_ordem(self, node):
       resultado = []
       if node:
           resultado.append(self._em_ordem(node.esquerda))
           resultado.append(node.nome + " com " + str(node.idade) + " anos")
           resultado.append(self._em_ordem(node.direita))
           return resultado
       #else: return " "

   def pre_ordem(self):
       return self._pre_ordem(self.raiz)

   def _pre_ordem(self, node):
       resultado = []
       if node:
           resultado.append(node.nome + " com " + str(node.idade) + " anos")
           resultado.append(self._pre_ordem(node.esquerda))
           resultado.append(self._pre_ordem(node.direita))
           return resultado
       #else: return " "

   def pos_ordem(self):
       return self._pos_ordem(self.raiz)

   def _pos_ordem(self, node):
       resultado = []
       if node:
           resultado.append(self._pos_ordem(node.esquerda))
           resultado.append(self._pos_ordem(node.direita))
           resultado.append(node.nome + " com " + str(node.idade) + " anos")
           return resultado
       #else: return " "


   def em_largura(self):
       if not self.raiz:
           return []
       resultado = []

       i = 0
       queue = [self.raiz]
       while queue:
           node = queue.pop(0)
           resultado.append("nivel " + str(i) + ": " + node.nome + " com " + str(node.idade) + " anos")
           if node.direita is None:
               return " "
           if node.esquerda is None:
               return " "
           if node.direita:
               queue.append(node.direita)
           if node.esquerda:
               i = i + 1
               queue.append(node.esquerda)
       return resultado

   def inversao(self, raiz):
      if raiz is None:
          return ""
      else:
           raiz.esquerda, raiz.direita = self.inversao(raiz.direita), self.inversao(raiz.esquerda)
           return raiz

   def imprimir(self, raiz):
       resultado = []
       if raiz:
           resultado.append(raiz.nome + " com " + str(raiz.idade) + " anos")
           resultado.append(self.imprimir(raiz.esquerda))
           resultado.append(self.imprimir(raiz.direita))
           return resultado


arvore = ArvoreBinaria()
def inserir_candidato():
   print("Vamos inserir os 10 candidatos a seguir\n")
   nome_candidato1 = str(input("Digite o nome do candidato 1:\n"))
   idade_candidato1 = int(input("Digite a idade do candidato 1:\n"))
   arvore.inserir(idade_candidato1, nome_candidato1)
   nome_candidato2 = str(input("Digite o nome do candidato 2:\n"))
   idade_candidato2 = int(input("Digite a idade do candidato 2:\n"))
   arvore.inserir(idade_candidato2, nome_candidato2)
   nome_candidato3 = str(input("Digite o nome do candidato 3:\n"))
   idade_candidato3 = int(input("Digite a idade do candidato 3:\n"))
   arvore.inserir(idade_candidato3, nome_candidato3)
   nome_candidato4 = str(input("Digite o nome do candidato 4:\n"))
   idade_candidato4 = int(input("Digite a idade do candidato 4:\n"))
   arvore.inserir(idade_candidato4, nome_candidato4)
   nome_candidato5 = str(input("Digite o nome do candidato 5:\n"))
   idade_candidato5 = int(input("Digite a idade do candidato 5:\n"))
   arvore.inserir(idade_candidato5, nome_candidato5)
   nome_candidato6 = str(input("Digite o nome do candidato 6:\n"))
   idade_candidato6 = int(input("Digite a idade do candidato 6:\n"))
   arvore.inserir(idade_candidato6, nome_candidato6)
   nome_candidato7 = str(input("Digite o nome do candidato 7:\n"))
   idade_candidato7 = int(input("Digite a idade do candidato 7:\n"))
   arvore.inserir(idade_candidato7, nome_candidato7)
   nome_candidato8 = str(input("Digite o nome do candidato 8:\n"))
   idade_candidato8 = int(input("Digite a idade do candidato 8:\n"))
   arvore.inserir(idade_candidato8, nome_candidato8)
   nome_candidato9 = str(input("Digite o nome do candidato 9:\n"))
   idade_candidato9 = int(input("Digite a idade do candidato 9:\n"))
   arvore.inserir(idade_candidato9, nome_candidato9)
   nome_candidato10 = str(input("Digite o nome do candidato 10:\n"))
   idade_candidato10 = int(input("Digite a idade do candidato 10:\n"))
   arvore.inserir(idade_candidato10, nome_candidato10)
   menu()

def imprimir_arvore():
   print("Imprimir arvore:")
   print(arvore.imprimir(arvore.raiz))
   print("\n")
   menu()

def tamanho_arvore():
   print("Quantos candidatos tem na árvore?")
   print(str(arvore.tamanho) + "\n")
   menu()

def percurso_em_ordem():
   print("Percurso de em-ordem:")
   print(arvore.em_ordem())
   print("\n")
   menu()

def percurso_pre_ordem():
   print("Percurso de pré-ordem:")
   print(arvore.pre_ordem())
   print("\n")
   menu()

def percurso_pos_ordem():
   print("Percurso de pós-ordem:")
   print(arvore.pos_ordem())
   print("\n")
   menu()

def arvore_inversa():
   print("Árvore inversa:")
   arvore.inversao(arvore.raiz)
   print(arvore.imprimir(arvore.raiz))
   print("\n")
   menu()

def percurso_em_largura():
   print("Percurso de largura:")
   print(arvore.em_largura())
   print("\n")
   menu()

def menu():
   print("Menu de opções, selecione qual você deseja acessar:\n")
   print("Inserir candidato: 1\n")
   print("Imprimir árvore: 2\n")
   print("Percurso em-ordem: 3\n")
   print("Percurso pré-ordem: 4\n")
   print("Percurso pós-ordem: 5\n")
   print("Árvore inversa: 6\n")
   print("Percurso em largura: 7\n")

   opcao_escolhida_menu = str(input("Escolha uma opção: "))

   if opcao_escolhida_menu == "1":
       inserir_candidato()
   elif opcao_escolhida_menu == "2":
       imprimir_arvore()
   elif opcao_escolhida_menu == "3":
       percurso_em_ordem()
   elif opcao_escolhida_menu == "4":
       percurso_pre_ordem()
   elif opcao_escolhida_menu == "5":
       percurso_pos_ordem()
   elif opcao_escolhida_menu == "6":
       arvore_inversa()
   elif opcao_escolhida_menu == "7":
       percurso_em_largura()
   else:
       print("Opção inválida!")

menu()