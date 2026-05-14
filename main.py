from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from dotenv import load_dotenv
import psycopg2
import os

load_dotenv()

app = FastAPI()

DB_CONFIG = {
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT")
}


class UsuarioSchema(BaseModel):
    nome: str
    senha: str


@app.post("/add-usuario")
def salvar_no_banco(usuario: UsuarioSchema):
    try:
        # 1. Abre a conexão
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()

        # 2. Executa o comando SQL de inserção
        comando_sql = "INSERT INTO usuarios (nome, senha) VALUES (%s, %s)"
        cur.execute(comando_sql, (usuario.nome, usuario.senha))

        # 3. Salva as alterações e fecha
        conn.commit()
        cur.close()
        conn.close()

        return {"status": "sucesso", "usuario": usuario.nome}
    
    except Exception as e:
        return {"status": "erro", "detalhes": str(e)}



@app.get("/add-usuario")
async def root():
    return {"message": "Hello World"}

