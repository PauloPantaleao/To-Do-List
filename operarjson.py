import json
def salvar_tarefa(lista):
    with open('tarefas.json', 'w') as tarefas:
        json.dump(lista, tarefas, indent=2)
def carregar_tarefa():
    try:
        with open('tarefas.json', 'r') as tarefas:
            dados = json.load(tarefas)
        return dados
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []
def adicionar_tarefa(desc, lista):
    tarefa = {'descricao': str(desc), 'conclusao': False}
    lista.append(tarefa)
def concluir_tarefa(lista, tarefa):
    lista[tarefa]['conclusao'] = True
def remover_tarefa(lista, tarefa):
    lista.pop(tarefa)