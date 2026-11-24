from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String, Date, ForeignKey

# se importa información del archivo configuracion
from configuracion import cadena_base_datos

# se genera enlace al gestor de base de datos
# para el ejemplo se usa la base de datos sqlite
engine = create_engine(cadena_base_datos)

Base = declarative_base()


class Clinica(Base):
    """
    Unidad de atención donde se prestan servicios médicos para mascotas.
    Una clínica tiene uno o varios consultorios.
    """
    __tablename__ = 'clinica'

    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
    direccion = Column(String(150), nullable=False)
    veterinario_responsable = Column(String(100), nullable=False)

    # relación 1 a muchos: una clínica -> varios consultorios
    consultorios = relationship("Consultorio", back_populates="clinica")

    def __repr__(self):
        return "Clinica: id=%d nombre=%s direccion=%s responsable=%s" % (
            self.id,
            self.nombre,
            self.direccion,
            self.veterinario_responsable)


class Consultorio(Base):
    """
    Consultorio que pertenece obligatoriamente a una sola clínica.
    Un consultorio tiene uno o varios veterinarios.
    """
    __tablename__ = 'consultorio'

    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
    especialidad = Column(String(100), nullable=False)

    # clave foránea obligatoria hacia la clínica
    clinica_id = Column(Integer, ForeignKey('clinica.id'), nullable=False)
    clinica = relationship("Clinica", back_populates="consultorios")

    # relación 1 a muchos: un consultorio -> varios veterinarios
    veterinarios = relationship("Veterinario", back_populates="consultorio")

    def __repr__(self):
        return "Consultorio: id=%d nombre=%s especialidad=%s clinica=%s" % (
            self.id,
            self.nombre,
            self.especialidad,
            self.clinica.nombre)


class Veterinario(Base):
    """
    Veterinario que pertenece únicamente a un consultorio.
    Un veterinario genera varias historias clínicas.
    """
    __tablename__ = 'veterinario'

    id = Column(Integer, primary_key=True)
    nombres = Column(String(100), nullable=False)
    apellidos = Column(String(100), nullable=False)
    correo = Column(String(100), nullable=False, unique=True)
    licencia = Column(String(50), nullable=False, unique=True)

    # clave foránea obligatoria hacia el consultorio
    consultorio_id = Column(Integer, ForeignKey('consultorio.id'),
                            nullable=False)
    consultorio = relationship("Consultorio", back_populates="veterinarios")

    # relación 1 a muchos: un veterinario -> varias historias clínicas
    historias = relationship("HistoriaClinica", back_populates="veterinario")

    def __repr__(self):
        return "Veterinario: id=%d %s %s correo=%s licencia=%s consultorio=%s" % (
            self.id,
            self.nombres,
            self.apellidos,
            self.correo,
            self.licencia,
            self.consultorio.nombre)


class HistoriaClinica(Base):
    """
    Registro de la atención brindada a una mascota.
    Debe estar asociada obligatoriamente al veterinario que la elaboró.
    """
    __tablename__ = 'historia_clinica'

    id = Column(Integer, primary_key=True)
    fecha_atencion = Column(Date, nullable=False)
    diagnostico = Column(String(200), nullable=False)
    tratamiento = Column(String(200), nullable=False)
    nombre_mascota = Column(String(100), nullable=False)

    # clave foránea obligatoria hacia el veterinario
    veterinario_id = Column(Integer, ForeignKey('veterinario.id'),
                            nullable=False)
    veterinario = relationship("Veterinario", back_populates="historias")

    def __repr__(self):
        return "HistoriaClinica: id=%d fecha=%s mascota=%s diagnostico=%s " \
               "tratamiento=%s veterinario=%s %s" % (
                   self.id,
                   self.fecha_atencion,
                   self.nombre_mascota,
                   self.diagnostico,
                   self.tratamiento,
                   self.veterinario.nombres,
                   self.veterinario.apellidos)


# se crean las tablas que no existan aún en la base de datos
Base.metadata.create_all(engine)
