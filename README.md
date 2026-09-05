# 📚 Livraria do Totoro

> 🌐 **Acesse a aplicação online:** [livraria-do-totoro.onrender.com](https://livraria-do-totoro.onrender.com/)

Aplicação web desenvolvida em **Python** e **Flask** que utiliza Inteligência Artificial Generativa (**Google Gemini**) para recomendar livros com base na descrição ou intenção de leitura do usuário. 

O sistema analisa a solicitação, identifica o livro mais adequado dentro do acervo disponível, exibe a capa dinamicamente e disponibiliza um link direto para compra na Amazon.

> 🎓 *Projeto desenvolvido como parte prática da Pós-Graduação em Inteligência Artificial e Machine Learning.*

---

## ✨ Funcionalidades

- 🔎 **Recomendação Inteligente:** Processamento de linguagem natural via Gemini AI para interpretação de intenção do leitor.
- 📖 **Catálogo Categorizado:** Organização por gêneros (Fantasia, Ciência, História, Romance, Ficção Científica e Ficção Histórica).
- 🖼 **Sistema Híbrido de Capas:** Busca dinâmica via Open Library API com *fallback* e cache para capas locais otimizadas.
- 🛒 **Monetização/Afiliados:** Geração automática de links de busca direta na Amazon.
- 🎨 **Interface Responsiva:** Layout moderno estilizado em CSS3.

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

## 🧠 Tecnologias Utilizadas

- **Backend:** Python 3, Flask, Gunicorn
- **IA Generativa:** Google Gemini API (`google-genai`)
- **Frontend:** HTML5, CSS3
- **APIs & Integrações:** Open Library API, Amazon Search
- **Hospedagem & CI/CD:** Render, GitHub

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

###👩‍💻 Autora
Larissa Pelissari — Desenvolvedora Full Stack, Pós-graduada em Inteligência Artificial & Machine Learning e Pós-graduanda em Engenharia de Software.

🔗 LinkedIn: linkedin.com/in/laripelissari

💻 GitHub: github.com/LariPelissari
