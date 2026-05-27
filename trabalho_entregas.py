pedidos = {}
entregadores = {}

def validar_id_pedido(id_pedido):
    if len(id_pedido) != 5:
        return False
    primeira = id_pedido[0]
    if not (primeira >= "A" and primeira <= "Z"):
        return False
    numeros = id_pedido[1:]
    valido = 0
    for c in numeros:
        if c >= "0" and c <= "9":
            valido = valido + 1
    if valido == 4:
        return True
    return False


def validar_id_entregador(id_entregador):
    if len(id_entregador) != 4:
        return False
    valido = 0
    for c in id_entregador:
        if c >= "0" and c <= "9":
            valido = valido + 1
    if valido == 4:
        return True
    return False


def capacidade(veiculo):
    if veiculo == "moto":
        return 2
    elif veiculo == "carro":
        return 4
    elif veiculo == "van":
        return 6
    return 0


def mostrar_pedido(id_pedido):
    p = pedidos[id_pedido]
    print("\nID:", id_pedido)
    print("Cliente:", p["cliente"])
    print("Endereco:", p["endereco"])
    print("Prioridade:", p["prioridade"])
    print("Descricao:", p["descricao"])
    print("Status:", p["status"])
    if p["entregador"] == "":
        print("Entregador: Sem entregador")
    else:
        print("Entregador:", p["entregador"])


def mostrar_entregador(id_entregador):
    e = entregadores[id_entregador]
    print("\nID:", id_entregador)
    print("Nome:", e["nome"])
    print("Veiculo:", e["veiculo"])
    print("Pedidos:", e["pedidos"])
    if len(e["pedidos"]) < capacidade(e["veiculo"]):
        print("Disponibilidade: Sim")
    else:
        print("Disponibilidade: Nao")


def cadastrar_pedido():
    print("\nCADASTRO DE PEDIDO")
    id_pedido = input("ID do pedido: ").upper()
    while validar_id_pedido(id_pedido) == False or id_pedido in pedidos:
        print("ID invalido ou ja cadastrado. Exemplo correto: A1234")
        id_pedido = input("ID do pedido: ").upper()
    cliente = input("Nome do cliente: ")
    endereco = input("Endereco: ")
    descricao = input("Descricao do pedido: ")
    prioridade = input("Prioridade [alta/normal]: ").lower()
    while prioridade != "alta" and prioridade != "normal":
        print("Prioridade invalida.")
        prioridade = input("Prioridade [alta/normal]: ").lower()
    pedidos[id_pedido] = {
        "cliente": cliente,
        "endereco": endereco,
        "prioridade": prioridade,
        "descricao": descricao,
        "status": "pendente",
        "entregador": "",
        "ordem": len(pedidos) + 1
    }
    print("Pedido cadastrado com sucesso.")


def cadastrar_entregador():
    print("\nCADASTRO DE ENTREGADOR")
    id_entregador = input("ID do entregador: ")
    while validar_id_entregador(id_entregador) == False or id_entregador in entregadores:
        print("ID invalido ou ja cadastrado. Use 4 digitos.")
        id_entregador = input("ID do entregador: ")
    nome = input("Nome do entregador: ")
    veiculo = input("Veiculo [moto/carro/van]: ").lower()
    while veiculo != "moto" and veiculo != "carro" and veiculo != "van":
        print("Veiculo invalido.")
        veiculo = input("Veiculo [moto/carro/van]: ").lower()
    entregadores[id_entregador] = {
        "nome": nome,
        "veiculo": veiculo,
        "pedidos": []
    }
    print("Entregador cadastrado com sucesso.")


def associar_entregador():
    print("\nASSOCIAR ENTREGADOR AO PEDIDO")
    hora = int(input("Digite a hora atual: "))
    if hora < 8 or hora > 18:
        print("Associacao fora do horario permitido.")
        return
    id_pedido = input("ID do pedido: ").upper()
    if id_pedido not in pedidos:
        print("Pedido nao encontrado.")
        return
    if pedidos[id_pedido]["status"] == "cancelado":
        print("Pedido cancelado nao pode receber entregador.")
        return
    if pedidos[id_pedido]["status"] == "entregue":
        print("Pedido ja foi entregue.")
        return
    if pedidos[id_pedido]["entregador"] != "":
        print("Pedido ja possui entregador.")
        return
    id_entregador = input("ID do entregador: ")
    if id_entregador not in entregadores:
        print("Entregador nao encontrado.")
        return
    if len(entregadores[id_entregador]["pedidos"]) >= capacidade(entregadores[id_entregador]["veiculo"]):
        print("Entregador sem disponibilidade.")
        return
    entregadores[id_entregador]["pedidos"].append(id_pedido)
    pedidos[id_pedido]["entregador"] = id_entregador
    pedidos[id_pedido]["status"] = "em rota"
    print("Pedido associado e colocado em rota.")


def remover_associacao():
    print("\nREMOVER ASSOCIACAO")
    id_pedido = input("ID do pedido: ").upper()
    if id_pedido not in pedidos:
        print("Pedido nao encontrado.")
        return
    id_entregador = pedidos[id_pedido]["entregador"]
    if id_entregador == "":
        print("Pedido nao possui entregador.")
        return
    if pedidos[id_pedido]["status"] == "entregue":
        print("Pedido entregue nao pode ser alterado.")
        return
    entregadores[id_entregador]["pedidos"].remove(id_pedido)
    pedidos[id_pedido]["entregador"] = ""
    pedidos[id_pedido]["status"] = "pendente"
    print("Associacao removida.")


def alterar_status():
    print("\nALTERAR STATUS")
    id_pedido = input("ID do pedido: ").upper()
    if id_pedido not in pedidos:
        print("Pedido nao encontrado.")
        return
    if pedidos[id_pedido]["status"] == "cancelado":
        print("Pedido cancelado nao pode ser reativado.")
        return
    print("1 - Pendente")
    print("2 - Em rota")
    print("3 - Entregue")
    print("4 - Cancelado")
    opcao = input("Escolha: ")
    if opcao == "1":
        if pedidos[id_pedido]["entregador"] != "":
            id_entregador = pedidos[id_pedido]["entregador"]
            entregadores[id_entregador]["pedidos"].remove(id_pedido)
        pedidos[id_pedido]["status"] = "pendente"
        pedidos[id_pedido]["entregador"] = ""
    elif opcao == "2":
        if pedidos[id_pedido]["entregador"] == "":
            print("Antes precisa associar um entregador.")
            return
        pedidos[id_pedido]["status"] = "em rota"
    elif opcao == "3":
        if pedidos[id_pedido]["entregador"] == "":
            print("Nao pode entregar sem entregador.")
            return
        pedidos[id_pedido]["status"] = "entregue"
        id_entregador = pedidos[id_pedido]["entregador"]
        if id_pedido in entregadores[id_entregador]["pedidos"]:
            entregadores[id_entregador]["pedidos"].remove(id_pedido)
    elif opcao == "4":
        if pedidos[id_pedido]["entregador"] != "":
            id_entregador = pedidos[id_pedido]["entregador"]
            if id_pedido in entregadores[id_entregador]["pedidos"]:
                entregadores[id_entregador]["pedidos"].remove(id_pedido)
        pedidos[id_pedido]["status"] = "cancelado"
        pedidos[id_pedido]["entregador"] = ""
    else:
        print("Opcao invalida.")
        return
    print("Status atualizado.")


def consultar_pedidos_status(status):
    lista = []
    for id_pedido in pedidos:
        if pedidos[id_pedido]["status"] == status:
            lista.append((pedidos[id_pedido]["ordem"], id_pedido))
    lista.sort()
    if len(lista) == 0:
        print("Nenhum pedido encontrado.")
        return
    for ordem, id_pedido in lista:
        mostrar_pedido(id_pedido)

def buscar_pedido():
    id_pedido = input("ID do pedido: ").upper()
    if id_pedido in pedidos:
        mostrar_pedido(id_pedido)
    else:
        print("Pedido nao encontrado.")

def entregadores_disponiveis():
    achou = False
    for id_entregador in entregadores:
        if len(entregadores[id_entregador]["pedidos"]) < capacidade(entregadores[id_entregador]["veiculo"]):
            mostrar_entregador(id_entregador)
            achou = True
    if achou == False:
        print("Nenhum entregador disponivel.")

def entregas_por_entregador():
    id_entregador = input("ID do entregador: ")
    if id_entregador not in entregadores:
        print("Entregador nao encontrado.")
        return
    achou = False
    for id_pedido in pedidos:
        if pedidos[id_pedido]["entregador"] == id_entregador and pedidos[id_pedido]["status"] == "entregue":
            mostrar_pedido(id_pedido)
            achou = True
    if achou == False:
        print("Nenhuma entrega encontrada.")

def relatorio():
    total = len(pedidos)
    pendente = 0
    rota = 0
    entregue = 0
    cancelado = 0
    for id_pedido in pedidos:
        if pedidos[id_pedido]["status"] == "pendente":
            pendente = pendente + 1
        elif pedidos[id_pedido]["status"] == "em rota":
            rota = rota + 1
        elif pedidos[id_pedido]["status"] == "entregue":
            entregue = entregue + 1
        elif pedidos[id_pedido]["status"] == "cancelado":
            cancelado = cancelado + 1
    print("\nRELATORIO OPERACIONAL")
    print("Total de pedidos:", total)
    print("Pendentes:", pendente)
    print("Em rota:", rota)
    print("Entregues:", entregue)
    print("Cancelados:", cancelado)
    print("\nPedidos de alta prioridade:")
    achou = False
    for id_pedido in pedidos:
        if pedidos[id_pedido]["prioridade"] == "alta" and pedidos[id_pedido]["status"] != "cancelado":
            mostrar_pedido(id_pedido)
            achou = True
    if achou == False:
        print("Nenhum pedido de alta prioridade.")
    maior_id = ""
    maior_qtd = -1
    for id_entregador in entregadores:
        qtd = 0
        for id_pedido in pedidos:
            if pedidos[id_pedido]["entregador"] == id_entregador and pedidos[id_pedido]["status"] == "entregue":
                qtd = qtd + 1
        if qtd > maior_qtd:
            maior_qtd = qtd
            maior_id = id_entregador
    if maior_id != "":
        print("\nEntregador com maior numero de entregas:")
        print("ID:", maior_id)
        print("Nome:", entregadores[maior_id]["nome"])
        print("Quantidade:", maior_qtd)

opcao = ""

while opcao != "0":
    print("\nSISTEMA FLUXONORTE")
    print("1 - Cadastrar pedido")
    print("2 - Cadastrar entregador")
    print("3 - Associar entregador a pedido")
    print("4 - Alterar status do pedido")
    print("5 - Remover associacao de entregador")
    print("6 - Pedidos pendentes")
    print("7 - Pedidos entregues")
    print("8 - Buscar pedido por ID")
    print("9 - Entregadores disponiveis")
    print("10 - Entregas por entregador")
    print("11 - Relatorio operacional")
    print("0 - Sair")
    opcao = input("Escolha uma opcao: ")
    if opcao == "1":
        cadastrar_pedido()
    elif opcao == "2":
        cadastrar_entregador()
    elif opcao == "3":
        associar_entregador()
    elif opcao == "4":
        alterar_status()
    elif opcao == "5":
        remover_associacao()
    elif opcao == "6":
        consultar_pedidos_status("pendente")
    elif opcao == "7":
        consultar_pedidos_status("entregue")
    elif opcao == "8":
        buscar_pedido()
    elif opcao == "9":
        entregadores_disponiveis()
    elif opcao == "10":
        entregas_por_entregador()
    elif opcao == "11":
        relatorio()
    elif opcao == "0":
        print("Sistema finalizado.")
    else:
        print("Opcao invalida.")