import hashlib
import json
import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

with open("exemplo-estado-ficticio.json", encoding="utf-8") as f:
    estado = json.load(f)

payload = json.dumps(estado, sort_keys=True, ensure_ascii=False)
payload_hash = hashlib.sha256(payload.encode()).hexdigest()

df = pd.DataFrame(estado["lancamentos"])
print(f"Lancamentos: {len(df)} | Total: R$ {df['valor'].sum():.2f}")

url = f"postgresql+psycopg2://{os.environ['POSTGRES_USER']}:{os.environ['POSTGRES_PASSWORD']}@localhost:5434/{os.environ['POSTGRES_DB']}"
engine = create_engine(url)

with engine.begin() as conn:
    conn.execute(text("CREATE SCHEMA IF NOT EXISTS bronze"))
    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS bronze.raw_estado_financeiro (
            id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            ingerido_em TIMESTAMPTZ NOT NULL DEFAULT now(),
            fonte TEXT NOT NULL,
            payload JSONB NOT NULL,
            payload_hash TEXT NOT NULL UNIQUE
        )
    """))
    resultado = conn.execute(text("""
        INSERT INTO bronze.raw_estado_financeiro (fonte, payload, payload_hash)
        VALUES ('arquivo-ficticio', CAST(:payload AS JSONB), :hash)
        ON CONFLICT (payload_hash) DO NOTHING
    """), {"payload": payload, "hash": payload_hash})

print("Gravado na bronze." if resultado.rowcount else "Ja existia: hash igual, nada duplicado.")