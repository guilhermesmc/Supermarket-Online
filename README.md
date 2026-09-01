# 🛒 Supermarket Online

Sistema web de supermercado desenvolvido com **Python e Flask**, com integração a **PostgreSQL** para gerenciamento de usuários, produtos e pedidos.

O projeto foi desenvolvido com o objetivo de praticar conceitos de desenvolvimento backend, integração com banco de dados, autenticação de usuários e operações **CRUD**, além da construção de uma aplicação web completa.

##  Funcionalidades

*  Cadastro e autenticação de usuários
*  Gerenciamento de usuários
*  Cadastro e gerenciamento de produtos
*  Exibição dinâmica dos produtos cadastrados
*  Adição de produtos ao catálogo
*  Gerenciamento de pedidos
*  Persistência dos dados utilizando PostgreSQL
*  Armazenamento seguro de senhas utilizando hash
*  Upload e exibição de imagens dos produtos
*  Interface web integrada ao backend Flask

##  Tecnologias utilizadas

### Backend

* **Python**
* **Flask**
* **PostgreSQL**
* **psycopg2**

### Frontend

* **HTML5**
* **CSS3**
* **Jinja2**

### Ferramentas

* **Git**
* **GitHub**
* **VS Code**

##  Estrutura do projeto

```text
Supermarket-Online/
│
├── Backend/
│   ├── routes/
│   ├── static/
│   │   └── uploads/
│   ├── templates/
│   └── server.py
│
├── CRUD/
│   ├── Database/
│   │   └── Tables/
│   └── services.py
│
└── .gitignore
```

##  Banco de dados

O sistema utiliza **PostgreSQL** como banco de dados relacional.

A aplicação possui tabelas responsáveis por armazenar informações relacionadas a:

* Usuários
* Produtos
* Pedidos
* Itens dos pedidos

O relacionamento entre essas entidades permite registrar os produtos disponíveis e associá-los aos pedidos realizados pelos usuários.

##  Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/guilhermesmc/Supermarket-Online.git
```

Entre no diretório:

```bash
cd Supermarket-Online
```

### 2. Crie um ambiente virtual

```bash
python -m venv venv
```

Ative o ambiente virtual.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install flask psycopg2
```

### 4. Configure o PostgreSQL

Crie um banco de dados PostgreSQL e configure as credenciais utilizadas pela aplicação.

> **Importante:** não coloque senhas ou outras credenciais diretamente no repositório. Utilize variáveis de ambiente ou um arquivo `.env` que esteja incluído no `.gitignore`.

### 5. Execute a aplicação

A partir do diretório do backend:

```bash
python server.py
```

Depois, acesse:

```text
http://127.0.0.1:5000
```


##  Objetivo do projeto

Este projeto foi desenvolvido como parte da minha jornada de aprendizado em **desenvolvimento backend com Python**.

O principal objetivo foi conseguir modelar sistemas que existem no cotidiano, no caso um supermercado, e transformá-lo em uma aplicação web, definindo suas regras de negócio e fluxo de trabalho, assim como em um supermercado real.

##  Próximos passos

Algumas funcionalidades que podem ser implementadas futuramente:

* [ ] Sistema completo de carrinho
* [ ] Finalização de pedidos
* [ ] Histórico de pedidos do usuário
* [ ] Melhorias no sistema de autenticação
* [ ] Validação mais robusta dos dados
* [ ] Testes automatizados
* [ ] Melhorias na interface e experiência do usuário

⭐ Se este projeto foi útil para você, considere deixar uma estrela no repositório!
