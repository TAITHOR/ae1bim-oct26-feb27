from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from crear_base_entidades import Clinica, Consultorio, Veterinario, \
    HistoriaClinica
from configuracion import cadena_base_datos

engine = create_engine(cadena_base_datos)
Session = sessionmaker(bind=engine)
session = Session()

# ---------------------------------------------------------------
# Uso de filter()
# ---------------------------------------------------------------

# 1. Consultorios cuya especialidad es Cirugía
print("Consultorios con especialidad Cirugía")
print("-" * 60)
consultorios = session.query(Consultorio).filter(
    Consultorio.especialidad == "Cirugía").all()
for consultorio in consultorios:
    print(consultorio)

# 2. Veterinarios que trabajan en la clínica "VetSalud Loja"
#    (se usa join para llegar desde Veterinario hasta Clínica)
print("\nVeterinarios de la clínica VetSalud Loja")
print("-" * 60)
veterinarios = session.query(Veterinario).join(Consultorio).join(
    Clinica).filter(Clinica.nombre == "VetSalud Loja").all()
for veterinario in veterinarios:
    print(veterinario)

# 3. Historias clínicas cuyo diagnóstico contiene la palabra
#    "Gastroenteritis"
print("\nHistorias clínicas con diagnóstico de Gastroenteritis")
print("-" * 60)
historias = session.query(HistoriaClinica).filter(
    HistoriaClinica.diagnostico.like("%Gastroenteritis%")).all()
for historia in historias:
    print(historia)

session.close()
