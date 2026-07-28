# 📦 Sistema de Controle de Estoque

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge\&logo=sqlite\&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge\&logo=pandas\&logoColor=white)

<p align="center">
  <img src="./img/controleDeEstoque(1).png" width="800">
</p>

<p align="center">
  <img src="./img/controleDeEstoque(2).png" width="390">
  <img src="./img/controleDeEstoque(3).png" width="390">
</p>

---

## 📌 Links

* **Repositório:** https://github.com/Leonardo-Daniel-SC/controle-estoque-python

---

## 📖 Sobre o projeto

Esse **Sistema de Controle de Estoque** é uma aplicação desenvolvida em **Python** com banco de dados **SQLite**, criada para realizar o gerenciamento de produtos de forma simples e eficiente por meio do terminal.

O sistema permite cadastrar produtos, atualizar quantidades, consultar itens específicos, listar todo o estoque e importar ou exportar dados para planilhas Excel utilizando a biblioteca **Pandas**.

O projeto foi desenvolvido com foco no aprendizado de Programação Orientada a Objetos (POO), manipulação de banco de dados e automação de tarefas.

---

## ✨ Funcionalidades

* ➕ Cadastro de novos produtos.
* 📦 Atualização automática da quantidade de itens existentes.
* ➖ Remoção de produtos do estoque.
* 🔍 Consulta de produtos pelo código.
* 📋 Listagem completa do estoque.
* 💾 Armazenamento permanente utilizando SQLite.
* 📤 Exportação do estoque para Excel (.xlsx).
* 📥 Importação de produtos a partir de planilhas Excel.
* ⚠️ Validação de quantidade disponível antes da remoção.
* 🖥️ Interface simples via terminal.

---

## 🛠️ Tecnologias utilizadas

* Python
* SQLite
* Pandas
* OpenPyXL

---

## 📂 Estrutura do projeto

```text
📁 controle-de-estoque
│
├── estoque.db
├── estoque.xlsx
├── app.py
├── README.md
└── img/
    ├── estoque-1.png
    ├── estoque-2.png
    └── estoque-3.png
```

---

## ▶️ Como executar

### Clone o repositório

```bash
git clone https://github.com/seu-usuario/nome-do-repositorio.git
```

### Entre na pasta

```bash
cd nome-do-repositorio
```

### Instale as dependências

```bash
pip install pandas openpyxl
```

### Execute o sistema

```bash
python app.py
```

---

## 💡 Menu do sistema

```text
1 - Adicionar produto
2 - Remover produto
3 - Consultar produto
4 - Listar produtos
5 - Exportar para Excel
6 - Importar do Excel
0 - Sair
```

---

## 📚 Conceitos praticados

Durante o desenvolvimento foram aplicados conceitos como:

* Programação Orientada a Objetos (POO)
* Classes e métodos
* Encapsulamento
* Manipulação de banco de dados SQLite
* Comandos SQL (CREATE, SELECT, INSERT e UPDATE)
* Manipulação de arquivos Excel
* Utilização da biblioteca Pandas
* Tratamento de exceções (`try`/`except`)
* Estruturas condicionais
* Laços de repetição
* Organização de código

---

## 🚀 Melhorias futuras

* 🗑️ Exclusão definitiva de produtos.
* ✏️ Edição de informações dos produtos.
* 📅 Registro de data e hora das movimentações.
* 👤 Cadastro de usuários.
* 🔐 Sistema de login.
* 📈 Relatórios de entrada e saída de estoque.
* 🌐 Interface gráfica utilizando Tkinter ou CustomTkinter.
* ☁️ Integração com banco de dados PostgreSQL ou MySQL.

---
