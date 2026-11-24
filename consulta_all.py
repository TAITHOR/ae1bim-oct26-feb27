from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from crear_base_entidades import Clinica, Consultorio, Veterinario, \
    HistoriaClinica
from configuracion import cadena_base_datos

engine = create_engine(cadena_base_datos)
Session = sessionmaker(bind=engine)
session = Session()

# ---------------------------------------------------------------
# Uso de all():
# Presentar las Clínicas y, por cada una de ellas, el número de
# Historias Clínicas asociadas.
# La relación es: Clínica -> Consultorios -> Veterinarios -> Historias
# ---------------------------------------------------------------
clinicas = session.query(Clinica).all()

print("Clínicas y número de historias clínicas asociadas")
print("-" * 60)
for clinica in clinicas:
    numero_historias = 0
    for consultorio in clinica.consultorios:
        for veterinario in consultorio.veterinarios:
            numero_historias = numero_historias + len(veterinario.historias)
    print(clinica)
    print("   Número de historias clínicas: %d" % numero_historias)

# ---------------------------------------------------------------
# Uso de all() en el resto de entidades
# ---------------------------------------------------------------
print("\nConsultorios registrados")
print("-" * 60)
for consultorio in session.query(Consultorio).all():
    print(consultorio)

print("\nVeterinarios registrados")
print("-" * 60)
for veterinario in session.query(Veterinario).all():
    print(veterinario)

print("\nHistorias clínicas registradas")
print("-" * 60)
for historia in session.query(HistoriaClinica).all():
    print(historia)

session.close()
