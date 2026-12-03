
import os

from app.core.database import Base, engine, SessionLocal
from app.models.models import Usuario
from app.core.security import gerar_hash_senha

Base.metadata.create_all(bind=engine)

nome = os.getenv("ADMIN_NAME")
email = os.getenv("ADMIN_EMAIL")
senha = os.getenv("ADMIN_PASSWORD")

if not nome or not email or not senha:
    print("Configure ADMIN_NAME, ADMIN_EMAIL e ADMIN_PASSWORD.")
else:
    db = SessionLocal()
    try:
        usuario = db.query(Usuario).filter(
            Usuario.email == email
        ).first()

        if usuario:
            print("Este administrador já existe.")
        else:
            usuario = Usuario(
                nome=nome,
                email=email,
                senha=gerar_hash_senha(senha),
                perfil="admin"
            )
            db.add(usuario)
            db.commit()
            print("Administrador criado com sucesso!")
    finally:
        db.close()
