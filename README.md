# ae1bim-oct26-feb27

Actividad AE1 – Uso de ORM con SqlAlchemy (Red de clínicas veterinarias)

**Estudiante:** José Antonio Gutiérrez Herrera
**Universidad:** UTPL – Desarrollo Basado en Plataformas Web

## Entidades

| Entidad | Atributos | Relación |
|---|---|---|
| Clinica | id, nombre, direccion, veterinario_responsable | 1 clínica → N consultorios |
| Consultorio | id, nombre, especialidad, clinica_id | pertenece a 1 clínica; 1 → N veterinarios |
| Veterinario | id, nombres, apellidos, correo, licencia, consultorio_id | pertenece a 1 consultorio; 1 → N historias |
| HistoriaClinica | id, fecha_atencion, diagnostico, tratamiento, nombre_mascota, veterinario_id | pertenece a 1 veterinario |

## Archivos

- `configuracion.py`: cadena de conexión a SQLite (`base_veterinaria.db`).
- `crear_base_entidades.py`: clases/entidades y creación de las tablas.
- `poblar_base.py`: ingreso de datos a todas las entidades.
- `consulta_all.py`: clínicas con su número de historias clínicas, y listado de todas las entidades.
- `consulta_filter.py`, `consulta_order_by.py`, `consulta_or.py`, `consulta_and.py`: consultas con cada método.

## Ejecución

```bash
pip install sqlalchemy
python crear_base_entidades.py
python poblar_base.py
python consulta_all.py
python consulta_filter.py
python consulta_order_by.py
python consulta_or.py
python consulta_and.py
```
