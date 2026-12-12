from tarefa_manager import TarefaManager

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