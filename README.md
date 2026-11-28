# Lista de Tarefas (terminal)

> 🚧 **Em desenvolvimento.** Projeto de estudo em Python, ainda incompleto.

Programa de linha de comando para gerenciar uma lista de tarefas. As tarefas ficam salvas em um arquivo JSON, então continuam lá quando o programa é fechado e aberto de novo.

Feito para praticar orientação a objetos (classes), manipulação de arquivos e JSON em Python.

## O que o programa faz

- [ ] Adicionar uma tarefa
- [ ] Listar as tarefas (pendentes e concluídas)
- [ ] Marcar uma tarefa como concluída
- [ ] Remover uma tarefa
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
├── main.py        # menu e loop principal
├── tarefa.py      # classe Tarefa
├── lista.py       # classe ListaDeTarefas (adicionar, listar, concluir, remover, salvar, carregar)
└── README.md
```

> Esta estrutura é a planejada e pode mudar durante o desenvolvimento.

## Tecnologias

- Python 3
- JSON (módulo `json` da biblioteca padrão)
- Git e GitHub

## O que estou aprendendo

Aprendendo POO e projeto atualmente em desenvolvimento...
