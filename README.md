<div align="center">

# 🛒 Supermarket Online

### Sistema de E-commerce para Supermercado desenvolvido com Flask, PostgreSQL e HTML/CSS

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-Web_Framework-black?style=for-the-badge&logo=flask)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-336791?style=for-the-badge&logo=postgresql)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3)

</div>

---

## 📖 Sobre o projeto

O **Supermarket Online** é um sistema de e-commerce desenvolvido com foco em estudos de desenvolvimento backend utilizando **Python** e **Flask**.

O projeto simula uma loja virtual de supermercado, permitindo o gerenciamento de usuários, autenticação, catálogo de produtos e estrutura para processamento de pedidos.

Durante o desenvolvimento foram aplicados conceitos importantes de desenvolvimento web, arquitetura em camadas, integração com banco de dados relacional e boas práticas de programação.

---

## ✨ Funcionalidades

- 👤 Cadastro de usuários
- 🔐 Login com autenticação
- 🔒 Senhas armazenadas com hash
- 🛍️ Catálogo de produtos
- 📦 Estrutura para gerenciamento de pedidos
- 🗄️ Persistência de dados utilizando PostgreSQL
- 🎨 Interface Web construída com HTML e CSS
- ⚡ Backend desenvolvido em Flask

---

# 🏗️ Arquitetura

```
Frontend
│
├── HTML
├── CSS
│
▼

Flask
│
├── Rotas
├── Autenticação
├── CRUD
│
▼

PostgreSQL
│
├── Usuários
├── Produtos
├── Pedidos
└── Itens do Pedido
```

---

# 🛠️ Tecnologias

| Tecnologia | Função |
|------------|--------|
| Python | Backend |
| Flask | Framework Web |
| PostgreSQL | Banco de Dados |
| psycopg2 | Comunicação com PostgreSQL |
| HTML5 | Interface |
| CSS3 | Estilização |
| Werkzeug | Hash de senhas |

---

# 📂 Estrutura do Projeto

```
Supermarket-Online/
│
├── auth/
├── database/
├── static/
│   ├── css/
│   └── images/
│
├── templates/
│
├── app.py
├── requirements.txt
└── README.md
```

---

# 🚀 Como executar

## Clone o repositório

```bash
git clone https://github.com/guilhermesmc/Supermarket-Online.git
```

Entre na pasta

```bash
cd Supermarket-Online
```

Crie um ambiente virtual

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

Instale as dependências

```bash
pip install -r requirements.txt
```

Configure o banco PostgreSQL e atualize as credenciais de conexão.

Execute a aplicação

```bash
python app.py
```

Depois acesse

```
http://localhost:5000
```

---

# 🗄️ Modelo do Banco

O sistema utiliza quatro entidades principais:

- Usuários
- Produtos
- Pedidos
- Itens do Pedido

Relacionamento:

```
Usuário
   │
   │ 1:N
   ▼
Pedidos
   │
   │ 1:N
   ▼
Itens do Pedido
   │
   │ N:1
   ▼
Produtos
```

---

# 🎯 Objetivos de aprendizado

Este projeto foi desenvolvido para praticar:

- Desenvolvimento Backend
- Flask
- PostgreSQL
- SQL
- CRUD
- Autenticação
- Hash de Senhas
- Organização de projetos
- Arquitetura Web
- Integração Frontend + Backend

---

# 📸 Screenshots

Em breve...

> Adicione imagens da tela inicial, login, cadastro e catálogo para enriquecer o README.

---

# 🚧 Melhorias Futuras

- Carrinho de compras
- Área administrativa
- Upload de imagens dos produtos
- Busca de produtos
- Filtro por categoria
- Paginação
- API REST
- Docker
- Deploy na AWS
- Testes automatizados

---

# 👨‍💻 Autor

**Guilherme Santos**

- LinkedIn: https://linkedin.com/in/guilhermesmc
- GitHub: https://github.com/guilhermesmc

---

<div align="center">

### ⭐ Se este projeto foi útil, deixe uma estrela no repositório!

</div>
