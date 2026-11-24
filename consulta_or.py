from sqlalchemy import create_engine, or_
from sqlalchemy.orm import sessionmaker

from crear_base_entidades import Clinica, Consultorio, Veterinario, \
    HistoriaClinica
from configuracion import cadena_base_datos

engine = create_engine(cadena_base_datos)
Session = sessionmaker(bind=engine)
session = Session()

# ---------------------------------------------------------------
# Uso de or_()
# ---------------------------------------------------------------

# 1. Consultorios con especialidad Dermatología o Cirugía
print("Consultorios de Dermatología o Cirugía")
print("-" * 60)
consultorios = session.query(Consultorio).filter(
    or_(Consultorio.especialidad == "Dermatología",
        Consultorio.especialidad == "Cirugía")).all()
for consultorio in consultorios:
    print(consultorio)

# 2. Clínicas ubicadas en Loja o en Ambato
print("\nClínicas ubicadas en Loja o Ambato")
print("-" * 60)
clinicas = session.query(Clinica).filter(
    or_(Clinica.direccion.like("%Loja%"),
        Clinica.direccion.like("%Ambato%"))).all()
for clinica in clinicas:
    print(clinica)

# 3. Historias clínicas de las mascotas Luna o Rocky, o cuyo
#    veterinario tiene apellidos que inician con "N"
print("\nHistorias clínicas de Luna, Rocky o de veterinarios con apellido N...")
print("-" * 60)
historias = session.query(HistoriaClinica).join(Veterinario).filter(
    or_(HistoriaClinica.nombre_mascota == "Luna",
        HistoriaClinica.nombre_mascota == "Rocky",
        Veterinario.apellidos.like("N%"))).all()
for historia in historias:
    print(historia)

session.close()
