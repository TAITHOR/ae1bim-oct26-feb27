from datetime import date

from sqlalchemy import create_engine, and_
from sqlalchemy.orm import sessionmaker

from crear_base_entidades import Clinica, Consultorio, Veterinario, \
    HistoriaClinica
from configuracion import cadena_base_datos

engine = create_engine(cadena_base_datos)
Session = sessionmaker(bind=engine)
session = Session()

# ---------------------------------------------------------------
# Uso de and_()
# ---------------------------------------------------------------

# 1. Consultorios de Medicina general que pertenecen a la clínica
#    "Patitas Felices Quito"
print("Consultorios de Medicina general en Patitas Felices Quito")
print("-" * 60)
consultorios = session.query(Consultorio).join(Clinica).filter(
    and_(Consultorio.especialidad == "Medicina general",
         Clinica.nombre == "Patitas Felices Quito")).all()
for consultorio in consultorios:
    print(consultorio)

# 2. Veterinarios de consultorios de Cirugía cuyo correo es del
#    dominio huellitas.ec
print("\nVeterinarios de Cirugía con correo @huellitas.ec")
print("-" * 60)
veterinarios = session.query(Veterinario).join(Consultorio).filter(
    and_(Consultorio.especialidad == "Cirugía",
         Veterinario.correo.like("%@huellitas.ec"))).all()
for veterinario in veterinarios:
    print(veterinario)

# 3. Historias clínicas atendidas en noviembre de 2026 en la clínica
#    "Huellitas Ambato"
print("\nHistorias clínicas de noviembre 2026 en Huellitas Ambato")
print("-" * 60)
historias = session.query(HistoriaClinica).join(Veterinario).join(
    Consultorio).join(Clinica).filter(
    and_(HistoriaClinica.fecha_atencion >= date(2026, 11, 1),
         HistoriaClinica.fecha_atencion <= date(2026, 11, 30),
         Clinica.nombre == "Huellitas Ambato")).all()
for historia in historias:
    print(historia)

session.close()
