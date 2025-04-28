
tarefas = []

add_tarefa = input("Digite [1] para adicionar uma tarefa ou [2] para ver a tarefa incluida")

if add_tarefa == "1":
    nome_tarefa = input("Escreva o nome da tarefa")
    data = input("Escreva a data de hoje")
    data_prazo = input("Escreva o prazo para completar a tarefa")
    conteudo = input("Escreva o conteudo da tarefa")

    tarefa = {
        "Nome" : nome_tarefa,
        "Data" : data,
        "Data_prazo" : data_prazo,
        "Conteudo" : conteudo
    }


elif add_tarefa == "2":
    for i, tarefa in enumerate(tarefas):
        print("\nTarefa {i}")
        for value, key in tarefa.items():
            print("{key} : {value}")
