from datetime import date

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# se importan las clases del archivo crear_base_entidades
from crear_base_entidades import Clinica, Consultorio, Veterinario, \
    HistoriaClinica

# se importa información del archivo configuracion
from configuracion import cadena_base_datos

# se genera enlace al gestor de base de datos
engine = create_engine(cadena_base_datos)

Session = sessionmaker(bind=engine)
session = Session()

# se evita duplicar la información si el archivo se ejecuta más de una vez
if session.query(Clinica).count() > 0:
    print("La base de datos ya tiene información registrada.")
    session.close()
    exit()

# ---------------------------------------------------------------
# Clínicas
# ---------------------------------------------------------------
clinica1 = Clinica(nombre="VetSalud Loja",
                   direccion="Av. Universitaria y 10 de Agosto, Loja",
                   veterinario_responsable="Carlos Jaramillo")
clinica2 = Clinica(nombre="Patitas Felices Quito",
                   direccion="Av. Amazonas N34-120, Quito",
                   veterinario_responsable="María Andrade")
clinica3 = Clinica(nombre="Huellitas Ambato",
                   direccion="Av. Cevallos y Montalvo, Ambato",
                   veterinario_responsable="Diego Villacís")

# ---------------------------------------------------------------
# Consultorios (cada uno asociado a una clínica)
# ---------------------------------------------------------------
consultorio1 = Consultorio(nombre="Consultorio 101",
                           especialidad="Medicina general", clinica=clinica1)
consultorio2 = Consultorio(nombre="Consultorio 102",
                           especialidad="Cirugía", clinica=clinica1)
consultorio3 = Consultorio(nombre="Consultorio 201",
                           especialidad="Dermatología", clinica=clinica2)
consultorio4 = Consultorio(nombre="Consultorio 202",
                           especialidad="Medicina general", clinica=clinica2)
consultorio5 = Consultorio(nombre="Consultorio 301",
                           especialidad="Cirugía", clinica=clinica3)

# ---------------------------------------------------------------
# Veterinarios (cada uno asociado a un consultorio)
# ---------------------------------------------------------------
veterinario1 = Veterinario(nombres="Ana Lucía", apellidos="Torres Ruiz",
                           correo="atorres@vetsalud.ec",
                           licencia="LIC-VET-1001", consultorio=consultorio1)
veterinario2 = Veterinario(nombres="Jorge Luis", apellidos="Cueva Ordóñez",
                           correo="jcueva@vetsalud.ec",
                           licencia="LIC-VET-1002", consultorio=consultorio2)
veterinario3 = Veterinario(nombres="Paola", apellidos="Benítez Mora",
                           correo="pbenitez@patitas.ec",
                           licencia="LIC-VET-2001", consultorio=consultorio3)
veterinario4 = Veterinario(nombres="Andrés", apellidos="Salazar Vega",
                           correo="asalazar@patitas.ec",
                           licencia="LIC-VET-2002", consultorio=consultorio4)
veterinario5 = Veterinario(nombres="Gabriela", apellidos="Núñez Paredes",
                           correo="gnunez@huellitas.ec",
                           licencia="LIC-VET-3001", consultorio=consultorio5)
veterinario6 = Veterinario(nombres="Santiago", apellidos="Álvarez Pérez",
                           correo="salvarez@huellitas.ec",
                           licencia="LIC-VET-3002", consultorio=consultorio5)

# ---------------------------------------------------------------
# Historias clínicas (cada una asociada al veterinario que la elaboró)
# ---------------------------------------------------------------
historias = [
    HistoriaClinica(fecha_atencion=date(2026, 9, 3),
                    diagnostico="Gastroenteritis",
                    tratamiento="Dieta blanda y metronidazol por 5 días",
                    nombre_mascota="Firulais", veterinario=veterinario1),
    HistoriaClinica(fecha_atencion=date(2026, 9, 15),
                    diagnostico="Control de vacunas",
                    tratamiento="Vacuna antirrábica",
                    nombre_mascota="Michi", veterinario=veterinario1),
    HistoriaClinica(fecha_atencion=date(2026, 10, 2),
                    diagnostico="Fractura de fémur",
                    tratamiento="Cirugía de osteosíntesis y reposo",
                    nombre_mascota="Rocky", veterinario=veterinario2),
    HistoriaClinica(fecha_atencion=date(2026, 10, 10),
                    diagnostico="Dermatitis alérgica",
                    tratamiento="Antihistamínico y champú medicado",
                    nombre_mascota="Luna", veterinario=veterinario3),
    HistoriaClinica(fecha_atencion=date(2026, 10, 18),
                    diagnostico="Sarna demodécica",
                    tratamiento="Ivermectina y baños semanales",
                    nombre_mascota="Toby", veterinario=veterinario3),
    HistoriaClinica(fecha_atencion=date(2026, 10, 25),
                    diagnostico="Otitis externa",
                    tratamiento="Limpieza de oídos y gotas óticas",
                    nombre_mascota="Max", veterinario=veterinario4),
    HistoriaClinica(fecha_atencion=date(2026, 11, 4),
                    diagnostico="Esterilización programada",
                    tratamiento="Ovariohisterectomía y analgésicos",
                    nombre_mascota="Canela", veterinario=veterinario5),
    HistoriaClinica(fecha_atencion=date(2026, 11, 8),
                    diagnostico="Gastroenteritis",
                    tratamiento="Suero oral y probióticos",
                    nombre_mascota="Bruno", veterinario=veterinario6),
    HistoriaClinica(fecha_atencion=date(2026, 11, 12),
                    diagnostico="Extracción de tumor cutáneo",
                    tratamiento="Cirugía y antibiótico por 7 días",
                    nombre_mascota="Nala", veterinario=veterinario5),
]

# se agregan los objetos a la sesión
# (al agregar las clínicas también se agregan los objetos relacionados)
session.add_all([clinica1, clinica2, clinica3])
session.add_all(historias)

# se confirman las transacciones
session.commit()

print("Información ingresada correctamente.")
print("Clínicas: %d" % session.query(Clinica).count())
print("Consultorios: %d" % session.query(Consultorio).count())
print("Veterinarios: %d" % session.query(Veterinario).count())
print("Historias clínicas: %d" % session.query(HistoriaClinica).count())

session.close()
