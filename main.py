import operarjson
import write
dados = operarjson.carregar_tarefa()
while True:
    write.line()
    write.title('TO-DO LIST')
    write.line()
    cont = 1
    for tarefa in dados:
        print(f'{cont}.', end=' ')
        if tarefa['conclusao'] == True:
            print('[x]', end=' ')
        else:
            print('[ ]', end=' ')
        print(f'{tarefa['descricao']}')
        cont += 1
    write.line()
    print('[A] Adicionar  [C] Concluir  [R] Remover  [S] Sair')
    write.line()
    escolha = ''
    while escolha not in ['A', 'C', 'R', 'S']:
        escolha = str(input()[0]).upper()
    write.line()
    if escolha == 'A':
        desc = str(input('Digite a tarefa:'))
        operarjson.adicionar_tarefa(desc, dados)
        operarjson.salvar_tarefa(dados)
    elif escolha == 'R':
        remover = -1
        while remover not in range(0, len(dados)):
            remover = int(input('Qual tarefa deseja remover?')) - 1
        operarjson.remover_tarefa(dados, remover)
        operarjson.salvar_tarefa(dados)
    elif escolha == 'C':
        concluir = -1
        while concluir not in range(0, len(dados)):
            concluir = int(input('Qual tarefa deseja concluir?')) - 1
        operarjson.concluir_tarefa(dados, concluir)
        operarjson.salvar_tarefa(dados)
    elif escolha == 'S':
        print('Encerrando aplicação...')
        operarjson.salvar_tarefa(dados)
        write.line()
        break
