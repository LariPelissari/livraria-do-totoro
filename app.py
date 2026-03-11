import os
import time
import urllib.parse
import traceback

import requests
from pathlib import Path
from dotenv import load_dotenv
from flask import Flask, render_template, request
from google import genai

ENV_PATH = Path(__file__).with_name(".env")
load_dotenv(dotenv_path=ENV_PATH, override=True)

key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY") or ""
print("ENV PATH:", ENV_PATH)
print("API KEY carregada?", bool(key), "| len=", len(key), "| prefix=", key[:6], "| tail=", key[-4:])

if not key:
    raise RuntimeError("GEMINI_API_KEY/GOOGLE_API_KEY não encontrada no .env")
client = genai.Client(api_key=key, http_options={"api_version": "v1beta"})
app = Flask(__name__)
MODEL_ID = "gemini-2.5-flash"

# =========================
# CATÁLOGO (seu acervo)
# =========================
CATALOGO = {
    "fantasia": [
        "História Sem Fim", "O Hobbit", "Harry Potter",
        "O Senhor dos Anéis", "As Crônicas de Nárnia", "O Nome do Vento"
    ],
    "ciência": [
        "Uma Breve História do Tempo", "O Gene Egoísta", "Cosmos",
        "O Universo Numa Casca de Noz", "O Andar do Bêbado"
    ],
    "história": [
        "Sapiens: Uma Breve História da Humanidade", "Armas, Germes e Aço",
        "Guerra e Paz", "O Diário de Anne Frank", "Brasil Uma História"
    ],
    "romance": [
        "Orgulho e Preconceito", "Diário de uma Paixão",
        "O Morro dos Ventos Uivantes", "Jane Eyre", "Romeu e Julieta"
    ],
    "ficção científica": [
        "O Problema dos Três Corpos", "Duna", "Neuromancer",
        "Fundação", "Snow Crash", "1984", "O Guia do Mochileiro das Galáxias"
    ],
    "ficção histórica": [
        "As Crônicas de Artur", "Crônicas Saxônicas", "As Aventuras de Sharpe",
         "A Menina que Roubava Livros", "O Pintassilgo", "O Tempo e o Vento"
    ],
}

CAPAS_MANUAIS = {
    "História Sem Fim": "/static/covers/historia-sem-fim.jpg",
    "O Hobbit": "/static/covers/o-hobbit.jpg",
    "Harry Potter": "/static/covers/harry-potter.jpg",
    "O Senhor dos Anéis": "/static/covers/o-senhor-dos-aneis.jpg",
    "As Crônicas de Nárnia": "/static/covers/as-cronicas-de-narnia.jpg",
    "O Nome do Vento": "/static/covers/o-nome-do-vento.jpg",
    "Uma Breve História do Tempo": "/static/covers/uma-breve-historia-do-tempo.jpg",
    "O Gene Egoísta": "/static/covers/o-gene-egoista.jpg",
    "Cosmos": "/static/covers/cosmos.jpg",
    "O Universo Numa Casca de Noz": "/static/covers/o-universo-numa-casca-de-noz.jpg",
    "O Andar do Bêbado": "/static/covers/o-andar-do-bebado.jpg",
    "Sapiens: Uma Breve História da Humanidade": "/static/covers/sapiens.png",
    "Armas, Germes e Aço": "/static/covers/armas-germes-e-aco.jpg",
    "Guerra e Paz": "/static/covers/guerra-e-paz.jpg",
    "O Diário de Anne Frank": "/static/covers/o-diario-de-anne-frank.jpg",
    "Brasil Uma História": "/static/covers/brasil-uma-historia.jpg",
    "Orgulho e Preconceito": "/static/covers/orgulho-e-preconceito.jpg",
    "Diário de uma Paixão": "/static/covers/diario-de-uma-paixao.jpg",
    "O Morro dos Ventos Uivantes": "/static/covers/o-morro-dos-ventos-uivantes.jpg",
    "Jane Eyre": "/static/covers/jane-eyre.jpg",
    "Romeu e Julieta": "/static/covers/romeu-e-julieta.jpg",
    "O Problema dos Três Corpos": "/static/covers/o-problema-dos-tres-corpos.jpg",
    "Duna": "/static/covers/duna.jpg",
    "Neuromancer": "/static/covers/neuromancer.jpg",
    "Fundação": "/static/covers/fundacao.png",
    "Snow Crash": "/static/covers/snow-crash.jpg",
    "1984": "/static/covers/1984.jpg",
    "O Guia do Mochileiro das Galáxias": "/static/covers/o-guia-do-mochileiro.jpg",
    "As Crônicas de Artur": "/static/covers/as-cronicas-de-artur.jpg",
    "Crônicas Saxônicas": "/static/covers/cronicas-saxonicas.jpg",
    "As Aventuras de Sharpe": "/static/covers/as-aventuras-de-sharpe.jpg",
    "A Menina que Roubava Livros": "/static/covers/a-menina que roubava-livros.jpg",
    "O Pintassilgo": "/static/covers/o-pintassilgo.jpg",
    "O Tempo e o Vento": "/static/covers/o-tempo-e-o-vento.jpg",

}

def todos_os_livros_set() -> set[str]:
    s = set()
    for livros in CATALOGO.values():
        s.update(livros)
    return s

def normalizar_titulo(txt: str) -> str:
    if not txt:
        return ""
    txt = txt.strip()
    txt = txt.strip('"\'')

    # remove markdown comum
    txt = txt.replace("**", "").replace("*", "").strip()
    return txt

def recomendar_livro(descricao: str) -> str:
    livros_validos = sorted(todos_os_livros_set())
    lista = ", ".join(livros_validos)

    prompt = f"""
Você é um bibliotecário inteligente.
Temos este acervo (e somente ele): [{lista}].

O usuário disse: "{descricao}"

Escolha o livro mais adequado do nosso acervo.
Responda APENAS com o título EXATO como aparece no acervo.
Se nada combinar, responda: Nenhum
""".strip()

    try:
        resp = client.models.generate_content(
            model=MODEL_ID,
            contents=prompt
        )
        titulo = normalizar_titulo(resp.text or "")
    except Exception as e:
        print("\n[ERRO GEMINI]", repr(e))
        traceback.print_exc()
        return "Erro ao conectar com a IA"

    if titulo == "Nenhum":
        return "Nenhum"
    if titulo not in todos_os_livros_set():
        # trava para impedir que a IA invente livro
        return "Nenhum"
    return titulo

# =========================
# CAPAS (Open Library)
# =========================
# Search API: https://openlibrary.org/search.json?q=... ([openlibrary.org](https://openlibrary.org/dev/docs/api/search?utm_source=chatgpt.com))
# Covers API: https://covers.openlibrary.org/b/id/{id}-M.jpg ([openlibrary.org](https://openlibrary.org/dev/docs/api/covers?utm_source=chatgpt.com))

_cover_cache: dict[str, tuple[str | None, float]] = {}
CACHE_TTL = 60 * 60 * 24  # 24h

def capa_openlibrary(titulo: str) -> str | None:
    now = time.time()
    cached = _cover_cache.get(titulo)
    if cached and (now - cached[1]) < CACHE_TTL:
        return cached[0]


    cover_url = None
    try:
        q = urllib.parse.quote(titulo)
        url = f"https://openlibrary.org/search.json?q={q}&limit=1&fields=cover_i,title"
        r = requests.get(url, timeout=8)
        r.raise_for_status()
        data = r.json()
        docs = data.get("docs", [])
        cover_i = docs[0].get("cover_i") if docs else None
        if cover_i:
            cover_url = f"https://covers.openlibrary.org/b/id/{cover_i}-M.jpg"
    except Exception:
        cover_url = None

    _cover_cache[titulo] = (cover_url, now)
    return cover_url

def capa_livro(titulo: str) -> str | None:
    if titulo in CAPAS_MANUAIS:
        return CAPAS_MANUAIS[titulo]
    return capa_openlibrary(titulo)

def montar_cards_catalogo():
    cards = {}
    for categoria, livros in CATALOGO.items():
        cards[categoria] = [{"title": t, "cover": capa_livro(t)} for t in livros]
    return cards

def amazon_link(titulo: str) -> str:
    q = urllib.parse.quote(titulo)
    return f"https://www.amazon.com.br/s?k={q}"

# =========================
# ROTAS
# =========================
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html", catalogo_cards=montar_cards_catalogo())

@app.route("/recomendar", methods=["POST"])
def recomendar():
    descricao = (request.form.get("descricao") or "").strip()
    resultado = recomendar_livro(descricao)

    link = None
    cover = None
    if resultado != "Nenhum" and "Erro" not in resultado:
        link = amazon_link(resultado)
        cover = capa_livro(resultado)

    return render_template(
        "index.html",
        catalogo_cards=montar_cards_catalogo(),
        resultado=resultado,
        link=link,
        cover=cover,
        descricao=descricao
    )

if __name__ == "__main__":
    app.run(debug=True)