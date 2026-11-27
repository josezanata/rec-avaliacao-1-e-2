# Sistema de Cadastro de Alunos

Projeto simples de aplicação web com Python, Flask e MySQL. Permite cadastrar, consultar, editar e excluir alunos.

## Ferramentas necessárias

- Python 3.10 ou superior
- Visual Studio Code
- MySQL Server (MySQL Workbench é recomendado para executar o SQL)

## 1. Criar o banco de dados

1. Abra o MySQL Workbench e conecte ao servidor local.
2. Abra o arquivo `database.sql`.
3. Execute o script usando o botão de raio.
4. Ele cria o banco `cadastro_alunos` e a tabela `alunos`.

## 2. Configurar a senha do MySQL

Abra `app.py` no VS Code. Na variável `DB_CONFIG`, altere `password` para a senha definida na instalação do MySQL:

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "SUA_SENHA_AQUI",
    "database": "cadastro_alunos"
}
```

Se o seu usuário root não tiver senha, deixe `password` como string vazia: `""`.

## 3. Instalar as bibliotecas e iniciar

Abra a pasta do projeto no VS Code. Abra o terminal (menu Terminal > Novo Terminal) e execute no Windows:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Se `python` não funcionar, tente usar `py` no lugar.

Quando o terminal indicar que o servidor está ativo, abra no navegador:

http://127.0.0.1:5000

Deixe o terminal aberto enquanto estiver usando o site. Para parar o servidor, pressione `Ctrl + C`.

## 4. Funcionalidades

- Cadastrar aluno com nome, idade, turma e e-mail.
- Consultar a lista de alunos cadastrados.
- Editar os dados de um aluno.
- Excluir um aluno.

## 5. Estrutura

```text
sistema_cadastro_alunos/
├── app.py
├── database.sql
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## 6. Entrega

Envie os arquivos do projeto para um repositório no GitHub e compartilhe o link na atividade do Classroom, conforme a orientação do professor.

Não publique senhas reais do MySQL em um repositório público.
