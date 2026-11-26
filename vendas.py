# Sistema de Gerenciamento e Analise de Vendas

vendas = list()

def menu():
    print('=' * 35)
    print('SISTEMA DE GERENCIAMENTO DE VENDAS')
    print('=' * 35)
    print('[1] Registrar venda')
    print('[2] Listar vendas')
    print('[3] Calcular faturamento')
    print('[4] Analisar produtos')
    print('[5] Relatório geral')
    print('[0] Sair')
    print('=' * 35)

def registrar_venda():

    nome = input('Nome do produto: ')

    while True:
        try:
            quant = int(input('Quantidade: '))
            if quant > 0:
                break
            else:
                print('ERRO! A quantidade deve ser maior do que zero.')
        except ValueError:
            print('ERRO! Utilize apenas números inteiros válidos.')

    while True:
        try:
            preco = float(input('Preço unitário: '))
            if preco > 0:
                break
            else:
                print('ERRO! O preço deve ser maior do que zero.')
        except ValueError:
            print('ERRO! Digite os valores corretamente.')

    total = quant * preco

    venda = {
        'nome': nome,
        'quantidade': quant,
        'preco_unitario': preco,
        'total': total
    }

    vendas.append(venda)



def calcular_faturamento():
    if not vendas:
        print('Nenhuma venda foi realizada.')
    else:
        faturamento_total = 0


        for venda in vendas:
            faturamento_total += venda['total']

        return faturamento_total


def listar_vendas():
    if not vendas:
        print('Nenhuma venda foi realizada.')
        return

    for venda in vendas:
        print('-' * 20)
        print(f'Produto: {venda['nome']}')
        print(f'Quantidade: {venda['quantidade']}')
        print(f'Preço: {venda['preco_unitario']:.2f}')
        print(f'Total: {venda['total']:.2f}')
        print('-' * 20)


def analise_produtos():
    if not vendas:
        print('Nenhum produto vendido para ser analisado.')
        return

    produtos = {}

    for venda in vendas:
        if venda['nome'] in produtos:
            produtos[venda['nome']] += venda['quantidade']
        else:
            produtos[venda['nome']] = venda['quantidade']

    maior_quant = 0
    nome_maior_quant = ''

    for nome, quantidade in produtos.items():
        if quantidade > maior_quant:
            maior_quant = quantidade
            nome_maior_quant = nome
    return nome_maior_quant, maior_quant


def relatorio_geral():
    if not vendas:
        print('Nenhuma venda foi realizada.')
        return

    total_unidades = 0
    total_vendas = len(vendas)

    for venda in vendas:
        total_unidades += venda['quantidade']

    faturamento = calcular_faturamento()

    ticket_medio = faturamento / total_vendas


    print(f'TOTAL DE UNIDADES VENDIDAS: {total_unidades}')
    print(f'TOTAL DE VENDAS REALIZADAS: {total_vendas}')
    print(f'FATURAMENTO GERAL: {faturamento:.2f}')
    print(f'TICKET MÉDIO: {ticket_medio:.2f}')
    nome, quantidade = analise_produtos()
    print(f'PRODUTO MAIS VENDIDO: {nome} - {quantidade} unidades')


            
    
   

        

# Programa Principal

while True: 
    menu()
    try:
        opc = int(input('Qual opção deseja escolher?: '))
    except ValueError:
        print('ERRO! Utilize apenas números inteiros válidos.')
        continue

    if opc == 0:
        print('Programa encerrado.')
        break
    elif opc == 1:
        registrar_venda()
    elif opc == 2:
        listar_vendas()
    elif opc == 3:
        faturamento = calcular_faturamento()
        if faturamento is not None:
            print(f'FATURAMENTO TOTAL: R$ {faturamento:.2f}')
    elif opc == 4:
        if not vendas:
            print('Nenhum produto vendido para ser analisado.')
        else:
            nome, quantidade = analise_produtos()
            print(f'PRODUTO MAIS VENDIDO: {nome} - {quantidade}')
    elif opc == 5:
        relatorio_geral()
    else:
        print('Digito inválido.')
        continue
