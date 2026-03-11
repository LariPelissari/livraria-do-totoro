# 📚 Livraria do Totoro

Aplicação web desenvolvida em **Python + Flask** que utiliza **Inteligência Artificial (Google Gemini)** para recomendar livros com base na descrição do usuário.

O sistema analisa o que o usuário deseja ler e sugere um livro do catálogo disponível, exibindo também a capa e um link direto para compra.

Essa aplicação foi desenvolvida como uma fase da minha pós graduação em Inteligência Artifical e Machine Learning.

---

## ✨ Funcionalidades

- 🔎 Recomendação de livros usando **IA generativa**
- 📖 Catálogo organizado por **categorias**
- 🖼 Exibição automática de **capas de livros**
- 🛒 Link direto para compra na **Amazon**
- 🎨 Interface responsiva com **HTML + CSS**
- 📚 Sistema híbrido de capas:
  - OpenLibrary API
  - Capas locais quando necessário

---

## 🖥 Preview

### Página inicial

![Preview](/assets/preview.jpg)

### Exemplo de recomendação

![Preview](assets/preview-2.jpg)
![Preview](assets/preview-3.jpg)

### Amostra do Acervo disponível

![Preview](assets/amostra-acervo.jpg)

---

## 🧠 Tecnologias utilizadas

- Python
- Flask
- HTML5
- CSS3
- Google Gemini API
- OpenLibrary API

---

## 📂 Estrutura do Projeto

```text
livraria-do-totoro/
├── assets/                  # Imagens de demonstração para o README
│   ├── preview.jpg
│   ├── preview-2.jpg
│   └── preview-3.jpg
├── static/                  # Arquivos estáticos (CSS, JS, Imagens)
│   ├── style.css            # Estilização da página
│   └── covers/              # Capas dos livros da livraria
├── templates/               # Templates HTML do Flask
│   └── index.html           # Página principal
├── .env.example             # Exemplo de variáveis de ambiente
├── .gitignore               # Arquivos ignorados pelo Git
├── app.py                   # Arquivo principal (Backend Flask)
├── README.md                # Documentação do projeto
└── requirements.txt         # Dependências do projeto

```

---
## ⚙️ Como executar o projeto localmente

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/livraria-do-totoro.git
cd livraria-do-totoro
```

### 2️⃣ Criar ambiente virtual
```bash
python -m venv venv
```

Ativar ambiente virtual:

Windows
```bash
venv\Scripts\activate
```

Mac/Linux
```bash
source venv/bin/activate
```

### 3️⃣ Instalar dependências
```bash
pip install -r requirements.txt
```

### 4️⃣ Configurar chave da API

Crie um arquivo .env baseado no .env.example:
```bash
GEMINI_API_KEY=sua_chave_aqui
```

Você pode obter uma chave em:
```bash
https://aistudio.google.com/
```
### 5️⃣ Executar aplicação
```bash
python app.py
```

O sistema estará disponível em:
```bash
http://127.0.0.1:5000
```

### 🔐 Variáveis de ambiente

Arquivo .env:
```bash
GEMINI_API_KEY=sua_chave_aqui
```
Esse arquivo não deve ser enviado ao GitHub.

#### 🚀 Possíveis melhorias futuras

Busca por autor

Sistema de avaliações de livros

Integração com banco de dados

Histórico de recomendações

Deploy online da aplicação

--- 
### 👨‍💻 Autor

Larissa Pelissari - Desenvolvedora de Software, apaixonada por criar experiências digitais inteligentes e acessíveis.

🔗 LinkedIn: https://www.linkedin.com/in/laripelissari/ 💻 GitHub: https://github.com/LariPelissari
Projeto desenvolvido como estudo de Inteligência Artificial aplicada a aplicações web.