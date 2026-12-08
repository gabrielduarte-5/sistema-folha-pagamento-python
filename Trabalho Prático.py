from math import isfinite

SALARIO_BASE = 2000.00


def moeda(valor):
    texto = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return "R$ " + texto


def lerNumero(mensagem, tipo=float):
    while True:
        try:
            valor = tipo(input(mensagem).replace(",", "."))

            if valor < 0:
                print("Erro: nao pode ser negativo.")
            elif not isfinite(valor):
                print("Erro: numero invalido.")
            else:
                return valor

        except (ValueError, OverflowError):
            print("Erro: digite um numero valido.")


class Colaborador:
    def __init__(self, matricula, nome):
        self.__matricula = matricula
        self.__nome = nome
        self.__salarioBase = SALARIO_BASE

    def getMatricula(self):
        return self.__matricula

    def getNome(self):
        return self.__nome

    def getSalarioBase(self):
        return self.__salarioBase

    def getTipo(self):
        return "Padrao"

    def calcularSalarioFinal(self):
        return self.__salarioBase

    def exibirDados(self):
        print("Matricula:", self.__matricula)
        print("Nome:", self.__nome)
        print("Tipo:", self.getTipo())
        print("Salario Base:", moeda(self.__salarioBase))


class ColaboradorPadrao(Colaborador):
    def exibirDados(self):
        super().exibirDados()
        print("Salario Final:", moeda(self.calcularSalarioFinal()))


class ColaboradorComissionado(Colaborador):
    def __init__(self, matricula, nome, valorVendas, percentualComissao):
        super().__init__(matricula, nome)
        self.__valorVendas = valorVendas
        self.__percentualComissao = percentualComissao

    def getTipo(self):
        return "Comissionado"

    def calcularComissao(self):
        return self.__valorVendas * self.__percentualComissao / 100

    def calcularSalarioFinal(self):
        return self.getSalarioBase() + self.calcularComissao()

    def exibirDados(self):
        super().exibirDados()
        print("Total de Vendas:", moeda(self.__valorVendas))
        print(f"Percentual de Comissao: {self.__percentualComissao:g}%")
        print("Comissao:", moeda(self.calcularComissao()))
        print("Salario Final:", moeda(self.calcularSalarioFinal()))


class ColaboradorProducao(Colaborador):
    def __init__(self, matricula, nome, quantidadePecas, valorPorPeca):
        super().__init__(matricula, nome)
        self.__quantidadePecas = quantidadePecas
        self.__valorPorPeca = valorPorPeca

    def getTipo(self):
        return "Producao"

    def calcularProdutividade(self):
        return self.__quantidadePecas * self.__valorPorPeca

    def calcularSalarioFinal(self):
        return self.getSalarioBase() + self.calcularProdutividade()

    def exibirDados(self):
        super().exibirDados()
        print("Bonus de Produtividade:", moeda(self.calcularProdutividade()))
        print("Salario Final:", moeda(self.calcularSalarioFinal()))


def buscar(lista, matricula):
    for c in lista:
        if c.getMatricula() == matricula:
            return c
    return None


colaboradores = []

while True:
    print("\n--- SISTEMA DE FOLHA DE PAGAMENTO ---")
    print("1 - Cadastrar colaborador")
    print("2 - Exibir informacoes de um colaborador")
    print("3 - Gerar folha de pagamento")
    print("4 - Exibir resumo da folha")
    print("5 - Encerrar o sistema")
    opcao = input("Escolha uma opcao: ").strip()

    if opcao == "1":
        print("\n--- CADASTRAR COLABORADOR ---")
        print("1 - Padrao | 2 - Comissionado | 3 - Producao")
        tipo = input("Tipo do colaborador: ").strip()
        if tipo not in ("1", "2", "3"):
            print("Tipo invalido.")
            continue

        matricula = lerNumero("Matricula: ", int)
        if buscar(colaboradores, matricula) is not None:
            print("Erro: matricula ja cadastrada.")
            continue

        nome = input("Nome: ").strip()
        while nome == "":
            print("Erro: o nome nao pode ficar vazio.")
            nome = input("Nome: ").strip()

        if tipo == "1":
            colaboradores.append(ColaboradorPadrao(matricula, nome))
        elif tipo == "2":
            vendas = lerNumero("Total de vendas no mes (R$): ")
            percentual = lerNumero("Percentual de comissao (%): ")
            colaboradores.append(ColaboradorComissionado(matricula, nome, vendas, percentual))
        else:
            valor = lerNumero("Valor por peca (R$): ")
            qtd = lerNumero("Quantidade de pecas produzidas: ", int)
            colaboradores.append(ColaboradorProducao(matricula, nome, qtd, valor))
        print("Colaborador cadastrado com sucesso!")

    elif opcao == "2":
        print("\n--- EXIBIR COLABORADOR ---")
        matricula = lerNumero("Matricula: ", int)
        c = buscar(colaboradores, matricula)
        if c is None:
            print("Colaborador nao encontrado.")
        else:
            print("-" * 30)
            c.exibirDados()

    elif opcao == "3":
        print("\n--- FOLHA DE PAGAMENTO ---")
        if len(colaboradores) == 0:
            print("Nenhum colaborador cadastrado.")
        for c in colaboradores:
            c.exibirDados()
            print("-" * 30)

    elif opcao == "4":
        print("\n--- RESUMO DA FOLHA ---")
        if len(colaboradores) == 0:
            print("Nenhum colaborador cadastrado.")
            continue
        soma = 0
        for c in colaboradores:
            soma += c.calcularSalarioFinal()
        print("Quantidade de colaboradores:", len(colaboradores))
        print("Soma total da folha:", moeda(soma))

        for tipo in ("Padrao", "Comissionado", "Producao"):
            somaTipo = 0
            qtd = 0
            for c in colaboradores:
                if c.getTipo() == tipo:
                    somaTipo += c.calcularSalarioFinal()
                    qtd += 1
            if qtd > 0:
                print("Media", tipo + ":", moeda(somaTipo / qtd))
            else:
                print("Media", tipo + ": sem colaboradores")
        print("Media geral:", moeda(soma / len(colaboradores)))

    elif opcao == "5":
        print("Sistema encerrado.")
        break

    else:
        print("Opcao invalida.")