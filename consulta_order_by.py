from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from crear_base_entidades import Clinica, Veterinario, HistoriaClinica
from configuracion import cadena_base_datos

engine = create_engine(cadena_base_datos)
Session = sessionmaker(bind=engine)
session = Session()

# ---------------------------------------------------------------
# Uso de order_by()
# ---------------------------------------------------------------

# 1. Clínicas ordenadas alfabéticamente por nombre
print("Clínicas ordenadas por nombre (A-Z)")
print("-" * 60)
for clinica in session.query(Clinica).order_by(Clinica.nombre).all():
    print(clinica)

# 2. Veterinarios ordenados por apellidos
print("\nVeterinarios ordenados por apellidos (A-Z)")
print("-" * 60)
for veterinario in session.query(Veterinario).order_by(
        Veterinario.apellidos).all():
    print(veterinario)

# 3. Historias clínicas ordenadas de la más reciente a la más antigua
print("\nHistorias clínicas ordenadas por fecha (más reciente primero)")
print("-" * 60)
for historia in session.query(HistoriaClinica).order_by(
        HistoriaClinica.fecha_atencion.desc()).all():
    print(historia)

session.close()
