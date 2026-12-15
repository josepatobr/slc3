# 📋 SLC3 — Produtividade & Gestão de Tarefas

O **SLC3** é a divisão de produtividade e organização de projetos do ecossistema SLC. Inspirado em workspaces modernos como o Notion, foi projetado para estruturar tarefas principais, etapas de andamento e fluxos de trabalho em um ambiente centralizado.

---

## ✨ Funcionalidades Principais

* **Gestão de Tarefas e Etapas:** Organização estruturada de demandas e estágios de execução.
* **Fluxo de Trabalho Visual:** Acompanhamento claro do progresso entre etapas de trabalho.
* **Ambiente Focado em Produtividade:** Interface limpa e objetiva para planejar e acompanhar atividades.

---

## 🛠️ Tecnologias Utilizadas

* **Backend:** Python, Django, PostgreSQL / SQLite
* **Frontend:** HTML5, CSS3, JavaScript
* **Infraestrutura & Ferramentas:** Git, Docker

---

## 🚀 Como Executar o Projeto

```bash
# Clone o repositório
git clone [https://github.com/josepatobr/slc3.git](https://github.com/josepatobr/slc3.git)

# Acesse a pasta do projeto
cd slc3

# Crie e ative um ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows

# Instale as dependências
pip install -r requirements.txt

# Execute as migrações e inicie o servidor
python manage.py migrate
python manage.py runserver