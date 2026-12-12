from datetime import date

class Tarefa:
    def __init__(self, id, titulo, descricao, prioridade, status, desc_status, data_criacao, data_conclusao):
        self.id = id
        self.titulo = titulo
        self.descricao = descricao
        self.prioridade = prioridade
        self.status = status
        self.desc_status = desc_status
        self.data_criacao = data_criacao
        self.data_conclusao = data_conclusao

class TarefaManager:
    def __init__(self):
        self.tarefas = []
        self.ids = []

    def adicionar_tarefa(self):
        print("\n=== Adicionar Tarefa ===")
        id = input("Digite o ID da tarefa: ")
        #verifica se o ID é um número inteiro
        while not id.isdigit() or int(id) in self.ids:
            print("O ID da tarefa deve ser um número inteiro e único. Por favor, digite novamente.")
            id = input("\nDigite o ID da tarefa: ")
        self.ids.append(int(id))

        titulo = input("\nDigite o título da tarefa: ")
        # verifica se o título tem menos que 150 caracteres
        while len(titulo) > 150:
            print("O título da tarefa não pode ter mais de 150 caracteres. Por favor, digite novamente.")
            titulo = input("\nDigite o título da tarefa: ")

        descricao = input("\nDigite a descrição da tarefa: ")
        # verifica se a descrição tem menos que 5000 caracteres
        while len(descricao) > 5000:
            print("A descrição da tarefa não pode ter mais de 5000 caracteres. Por favor, digite novamente.")
            descricao = input("\nDigite a descrição da tarefa: ")

        prioridade = input("\nSelecione a prioridade da tarefa: [1] Baixa, [2] Média, [3] Alta: ")
        # verifica se a prioridade é 1, 2 ou 3
        if prioridade in ["1", "2", "3"]:
            if prioridade == "1":
                prioridade = "Baixa"
            elif prioridade == "2":
                prioridade = "Média"
            else:
                prioridade = "Alta"
        else:
            while prioridade not in ["1", "2", "3"]:
                print("A prioridade da tarefa deve ser 1, 2 ou 3. Por favor, digite novamente.")
                prioridade = input("\nSelecione a prioridade da tarefa: [1] Baixa, [2] Média, [3] Alta: ")

        status = input("\nEscolha o status da tarefa: [1] Pendente, [2] Em andamento, [3] Concluída: ")
        # verifica se o status é 1, 2 ou 3
        if status in ["1", "2", "3"]:
            if status == "1":
                status = "Pendente"
            elif status == "2":
                status = "Em andamento"
            else:
                status = "Concluída"
        else:
            while status not in ["1", "2", "3"]:
                print("O status da tarefa deve ser 1, 2 ou 3. Por favor, digite novamente.")
                status = input("\nEscolha o status da tarefa: [1] Pendente, [2] Em andamento, [3] Concluída: ")

        desc_status = input("\nDigite a descrição do status da tarefa: ")
        # verifica se a descrição do status tem menos que 250 caracteres
        while len(desc_status) > 250:
            print("A descrição do status da tarefa não pode ter mais de 250 caracteres. Por favor, digite novamente.")
            desc_status = input("\nDigite a descrição do status da tarefa: ")

        data_criacao = date.today().strftime("%d/%m/%Y")
        print(f"\nData de criação da tarefa: {data_criacao}")

        data_conclusao = date.today().strftime("%d/%m/%Y") if status == "3" else None
        if data_conclusao:
            print(f"Data de conclusão da tarefa: {data_conclusao}")

        try:
            tarefa = Tarefa(id, titulo, descricao, prioridade, status, desc_status, data_criacao, data_conclusao)
            self.tarefas.append(tarefa)
            print("\n====== Tarefa Adicionada! ======")
        except ValueError as e:
            print(f"\nErro ao adicionar tarefa: {e}")

    def listar_tarefas(self):
        if not self.tarefas:
            print("\nNenhuma tarefa cadastrada.")
            return

        print("\n=== Lista de Tarefas ===")
        for tarefa in self.tarefas:
            print(f"\n=== Tarefa {tarefa.id} ===")
            print(f"Título: {tarefa.titulo}")
            print(f"Descrição: {tarefa.descricao}")
            print(f"Prioridade: {tarefa.prioridade}")
            print(f"Status: {tarefa.status}")
            print(f"Descrição do Status: {tarefa.desc_status}")
            print(f"Data de Criação: {tarefa.data_criacao}")
            if tarefa.data_conclusao:
                print(f"Data de Conclusão: {tarefa.data_conclusao}")

            passar = input("\nPressione Enter para continuar...")

    def atualizar_status(self):
        if not self.tarefas:
            print("\nNenhuma tarefa cadastrada.")
            return

        tarefa_encontrada = None

        while True:
            id = input("\nDigite o ID da tarefa que deseja atualizar o status (ou 'sair' para cancelar): ")

            if id.lower() == "sair":
                print("\nOperação cancelada.")
                return
            for tarefa in self.tarefas:
                if tarefa.id == id:
                    tarefa_encontrada = tarefa
                    break

            if tarefa_encontrada:
                break
            else:
                print("\nTarefa não encontrada.")

        print(f"\nTarefa encontrada: {tarefa_encontrada.titulo}")

        status = input("\nEscolha o novo status da tarefa: [1] Pendente, [2] Em andamento, [3] Concluída: ")

        while status not in ["1", "2", "3"]:
            print("O status da tarefa deve ser 1, 2 ou 3. Por favor, digite novamente.")
            status = input("\nEscolha o novo status da tarefa: [1] Pendente, [2] Em andamento, [3] Concluída: ")

        if status == "1":
            tarefa_encontrada.status = "Pendente"
            tarefa_encontrada.data_conclusao = None
        elif status == "2":
            tarefa_encontrada.status = "Em andamento"
            tarefa_encontrada.data_conclusao = None
        else:
            tarefa_encontrada.status = "Concluída"
            tarefa_encontrada.data_conclusao = date.today().strftime("%d/%m/%Y")

        print("\nStatus da tarefa atualizado com sucesso!")

    def remover_tarefa(self):
        if not self.tarefas:
            print("\nNenhuma tarefa cadastrada.")
            return
        
        tarefa_encontrada = None
        
        while True:
            id = input("\nDigite o ID da tarefa que deseja remover (ou 'sair' para cancelar): ")
        
            if id.lower() == "sair":
                print("\nOperação cancelada.")
                return
            for tarefa in self.tarefas:
                if tarefa.id == id:
                    tarefa_encontrada = tarefa
                    break
        
            if tarefa_encontrada:
                break
            else:
                print("\nTarefa não encontrada.")

        self.tarefas.remove(tarefa_encontrada)
        print("\nTarefa removida com sucesso!")

class Menu:
    def __init__(self):
        self.tarefa_manager = TarefaManager()

    def exibir_menu(self):
        while True:
            print("\n=== Menu de Tarefas ===")
            print("[1] Adicionar Tarefa")
            print("[2] Listar Tarefas")
            print("[3] Atualizar Status da Tarefa")
            print("[4] Remover Tarefa")
            print("[5] Sair")

            opcao = input("\nEscolha uma opção: ").strip()

            if opcao == "1":
                self.tarefa_manager.adicionar_tarefa()

            elif opcao == "2":
                self.tarefa_manager.listar_tarefas()

            elif opcao == "3":
                self.tarefa_manager.atualizar_status()

            elif opcao == "4":
                self.tarefa_manager.remover_tarefa()

            elif opcao == "5":
                print("\nSaindo do programa...")
                break

if __name__ == "__main__":
    menu = Menu()
    menu.exibir_menu()