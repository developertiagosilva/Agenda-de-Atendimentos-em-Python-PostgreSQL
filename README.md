# 📅 Agenda de Atendimentos — Python + PostgreSQL

## 📖 Sobre o Projeto

O projeto **Agenda de Atendimentos** foi desenvolvido com o objetivo de praticar conceitos fundamentais de programação backend utilizando Python e PostgreSQL.

O sistema funciona via terminal e permite:

- cadastrar atendimentos
- listar atendimentos
- conectar Python ao PostgreSQL
- utilizar funções
- utilizar estruturas de repetição
- trabalhar com SQL
- organizar código em arquivos separados

---

## 🚀 Tecnologias Utilizadas

- Python
- PostgreSQL
- Psycopg2
- SQL
- VS Code

---

## 📂 Estrutura do Projeto

```text
AGENDA_ATENDIMENTOS/
│
├── main.py
├── database.py
├── requirements.txt
└── venv/
```

---

## 🧠 Conceitos Estudados

### Python

- Funções (`def`)
- Estrutura de repetição (`while`)
- Estruturas condicionais (`if`, `elif`, `else`)
- Entrada de dados (`input()`)
- Importação de arquivos
- Organização de código
- Tratamento de erros

---

### PostgreSQL

- Criação de banco de dados
- Criação de tabelas
- INSERT INTO
- SELECT
- Tipos de dados
- PRIMARY KEY
- SERIAL

---

### Psycopg2

Biblioteca responsável pela conexão entre Python e PostgreSQL.

Instalação:

```bash
pip install psycopg2-binary
```

---

## ⚙️ Funcionalidades do Sistema

✅ Cadastro de atendimentos  
✅ Listagem de atendimentos  
✅ Integração com PostgreSQL  
✅ Menu interativo no terminal  
✅ Persistência de dados  

---

## 🗄️ Estrutura da Tabela

```sql
CREATE TABLE IF NOT EXISTS atendimentos (
    id SERIAL PRIMARY KEY,
    cliente VARCHAR(100),
    servico VARCHAR(100),
    data_vencimento VARCHAR(30),
    status VARCHAR(30)
)
```

---

## ▶️ Como Executar o Projeto

### 1️⃣ Criar ambiente virtual

```bash
python -m venv venv
```

### 2️⃣ Ativar ambiente virtual

Windows:

```bash
venv\\Scripts\\activate
```

### 3️⃣ Instalar dependências

```bash
pip install psycopg2-binary
```

### 4️⃣ Criar banco PostgreSQL

```sql
CREATE DATABASE agenda;
```

### 5️⃣ Executar o projeto

```bash
python main.py
```

---

## 📌 Conceitos SQL Utilizados

### CREATE TABLE

Criação da tabela de atendimentos.

### INSERT INTO

Cadastro de novos atendimentos.

### SELECT

Listagem dos registros cadastrados.

---

## 🔄 Fluxo do Sistema

```text
Usuário inicia o sistema
↓
Menu aparece
↓
Usuário escolhe opção
↓
Função executa
↓
Python envia SQL ao PostgreSQL
↓
Banco salva ou retorna dados
↓
Sistema volta ao menu
```

---

## 📚 Conhecimentos Desenvolvidos

Durante o desenvolvimento do projeto foram praticados:

- lógica de programação
- CRUD básico
- integração Python + PostgreSQL
- backend com terminal
- organização de projetos
- manipulação de banco de dados
- separação de responsabilidades

---

## 🚀 Melhorias Futuras

- Atualização de atendimentos
- Exclusão de registros
- Busca por cliente
- Interface gráfica
- API REST com FastAPI
- Dashboard
- Deploy em nuvem

---

## 👨‍💻 Autor

Projeto desenvolvido para fins de estudo e prática em desenvolvimento backend com Python e PostgreSQL.

---