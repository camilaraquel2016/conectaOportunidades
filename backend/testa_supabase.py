import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv(".env.local")

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

if not url or not key:
    raise ValueError("Configure SUPABASE_URL e SUPABASE_KEY no .env.local")

supabase = create_client(url, key)


resposta = (
    supabase.table("oportunidades")
    .insert({
        "titulo": "Estágio em Suporte e Sistemas",
        "tipo_categoria": "estagio",
        "instituicao_empresa": "IFPI / Teresina",
        "descricao_requisitos": "Apoio em sistemas, atendimento e documentação técnica.",
        "link_ou_contato": "https://www.ifpi.edu.br",
    })
    .execute()
)

print("Gravado com sucesso:", resposta.data)