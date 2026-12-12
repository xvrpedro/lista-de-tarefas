# Lista de Tarefas (terminal)

> 🚧 **Em desenvolvimento.** Projeto de estudo em Python, ainda incompleto.

Programa de linha de comando para gerenciar uma lista de tarefas. Por enquanto as tarefas ficam só na memória e se perdem ao fechar; o próximo passo é salvar em JSON.

## O que o programa faz

- [X] Adicionar uma tarefa
- [X] Listar as tarefas (pendentes e concluídas)
- [X] Marcar uma tarefa como concluída
- [X] Remover uma tarefa
- [ ] Salvar as tarefas em `tarefas.json`
- [ ] Carregar as tarefas salvas ao iniciar
- [ ] Tratar erros básicos (arquivo inexistente, número inválido, título vazio)

## Como rodar

Requisitos: Python 3.10 ou superior.

```bash
git clone https://github.com/xvrpedro/lista-de-tarefas.git
cd lista-de-tarefas
python main.py
```

## Estrutura do projeto

```
lista-de-tarefas/
├── main.py             # inicia o programa
├── menu.py             # classe Menu (opções e loop principal)
├── tarefa_manager.py   # classe TarefaManager (adicionar, listar, atualizar status, remover)
├── tarefa.py           # classe Tarefa
└── README.md
```

> Esta estrutura é a planejada e pode mudar durante o desenvolvimento.

## Tecnologias

- Python 3
- JSON (módulo `json` da biblioteca padrão)
- Git e GitHub

## O que estou aprendendo

Aprendi a separar o código em classes e a validar a entrada antes de converter.