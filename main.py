from datetime import date

class Tarefa:
    def __init__(self, titulo, descricao, prioridade, status, desc_status, data_criacao, data_conclusao):
        self.titulo = titulo
        self.descricao = descricao
        self.prioridade = bool(prioridade)
        self.status = ["Pendente", "Em andamento", "Concluída"]
        self.desc_status = desc_status
        self.data_criacao = date.today().strftime("%d/%m/%Y")
        self.data_conclusao = data_conclusao



tarefa_code = Tarefa(
    titulo="Lançar código",
    descricao="Lançar o código da aplicação\n",
    prioridade=True,
    status="Pendente",
    desc_status="A tarefa está pendente e precisa ser iniciada.\n",
    data_criacao=None,
    data_conclusao=None
)

print(f"Título: {tarefa_code.titulo}")
print(f"Descrição: {tarefa_code.descricao}")
print(f"Prioridade: {tarefa_code.prioridade}")
print(f"Status: {tarefa_code.status}")
print(f"Data de Criação: {tarefa_code.data_criacao}")
print(f"Data de Conclusão: {tarefa_code.data_conclusao}")