"""Genera los documentos sintéticos SIM-PIMS de cada versión 2019–2026 (paso D, segunda parte).

Fuente única: bd_pims_unsa/simulacion_2019_2026_datos.py (versiones, auditorías, hallazgos, capacitaciones, riesgos).
Salida:
  simulacion/documentos/SIM-PIMS-nn_<tema>_v3.1_2026.md          versión vigente (la que audita AUD-2026-001)
  simulacion/documentos/historico/SIM-PIMS-nn_<tema>_vX.Y_AAAA.md  versiones anteriores
  simulacion/documentos/historico/INDICE_versiones_vigentes_por_anio.md
Las rutas coinciden con core_documentversion.file de la BD-PIMS-UNSA.

Reglas:
  * Cada texto usa los nombres vigentes a la fecha de la versión: OUIS (hasta 2021) / OTI; coordinación del PIMS
    OUIS → oficial por encargo en la Secretaría General (2022-07) → OPDP (2025-04); CSI → CPSI (2022-07);
    D.S. N.° 003-2013-JUS → D.S. N.° 016-2024-JUS (2025-03-30); ISO/IEC 27701:2019 → 2025 (versiones de 2026).
  * Los vacíos de cada versión son los que registran las auditorías de la historia; la v3.1 conserva los 13 vacíos
    sembrados de simulacion/clave/clave_simulacion.md (mismas secciones).
  * Desde 2020-07-10 (HAL-2019-003) cada documento lleva su historial de cambios.

Uso: python simulacion/generar_documentos_SIM-PIMS_2019-2026.py
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "bd_pims_unsa"))
import simulacion_2019_2026_datos as D  # noqa: E402

DOCS = AQUI / "documentos"
HIST = DOCS / "historico"
ROTULO = ("> **DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.** Elaborado para el TIF de Auditoría de Sistemas (UNSA, 2026-B). "
          "No es un documento oficial de la Universidad Nacional de San Agustín de Arequipa. Unidades, personas, cargos, "
          "correos y cifras son ficticios.")
TITULOS = {
    "SIM-PIMS-01": "Contexto y alcance del Sistema de Gestión de Información de Privacidad (PIMS)",
    "SIM-PIMS-02": "Política de privacidad de la información",
    "SIM-PIMS-03": "Roles, responsabilidades y autoridades del PIMS",
    "SIM-PIMS-04": "Metodología de evaluación de riesgos de privacidad",
    "SIM-PIMS-05": "Plan de tratamiento de riesgos y declaración de aplicabilidad",
    "SIM-PIMS-06": "Objetivos de privacidad {anio} e indicadores",
    "SIM-PIMS-07": "Programa de capacitación y concienciación en privacidad",
    "SIM-PIMS-08": "Procedimiento de control de la información documentada del PIMS",
    "SIM-PIMS-09": "Registro de actividades de tratamiento de datos personales",
    "SIM-PIMS-10": "Procedimiento de atención de solicitudes ARCO-P",
    "SIM-PIMS-11": "Procedimiento de gestión de incidentes de seguridad y privacidad",
    "SIM-PIMS-12": "Programa de auditoría interna del PIMS {anio}",
    "SIM-PIMS-13": "Acta de revisión por la dirección del PIMS {anio}",
    "SIM-PIMS-14": "Registro de no conformidades y acciones correctivas del PIMS",
}


# ------------------------------------------------------------------------------------------------ contexto por fecha
class C:
    def __init__(self, fecha, version):
        self.f, self.v, self.y = fecha, version, int(fecha[:4])
        self.nueva = fecha >= "2026-01-01"  # versiones 3.1: ISO/IEC 27701:2025
        self.ed = "ISO/IEC 27701:2025" if self.nueva else "ISO/IEC 27701:2019"
        r22 = fecha >= "2022-01-01"
        self.ti = "Oficina de Tecnologías de la Información (OTI)" if r22 else "Oficina Universitaria de Informática y Sistemas (OUIS)"
        self.ti_s = "OTI" if r22 else "OUIS"
        self.jti = "Jefe de la OTI" if r22 else "Jefe de la OUIS"
        self.cal = "Oficina de Gestión de la Calidad" if r22 else "Oficina Universitaria de Calidad"
        self.aj = "Oficina de Asesoría Jurídica" if r22 else "Oficina Universitaria de Asesoría Legal"
        self.jaj = "Jefa de la " + self.aj
        self.rrhh = "Unidad de Recursos Humanos" if r22 else "Subdirección de Recursos Humanos"
        enc, opdp = fecha >= "2022-07-01", fecha >= "2025-04-01"
        self.com = "Comité de Privacidad y Seguridad de la Información (CPSI)" if enc else "Comité de Seguridad de la Información (CSI)"
        self.com_s = "CPSI" if enc else "CSI"
        if opdp:
            self.coord, self.coord_u, self.coord_s = "Jefa de la OPDP", "Oficina de Protección de Datos Personales (OPDP)", "OPDP"
            self.mail = "opdp@unsa-simulada.example"
        elif enc:
            self.coord, self.coord_u, self.coord_s = "Oficial de datos personales (encargo)", "Secretaría General", "Secretaría General"
            self.mail = "proteccion.datos@unsa-simulada.example"
        else:
            self.coord, self.coord_u, self.coord_s = "Jefe de la OUIS (coordinador del PIMS)", self.ti, "OUIS"
            self.mail = "seguridad.informacion@unsa-simulada.example"
        self.reg = "D.S. N.° 016-2024-JUS" if fecha >= "2025-03-30" else "D.S. N.° 003-2013-JUS"
        self.i27001 = "ISO/IEC 27001:2022" if fecha >= "2023-08-31" else "ISO/IEC 27001:2013"
        self.plataforma = "Sistema PIMS-UNSA" if r22 else f"repositorio documental de la {self.ti_s}"
        self.cifra = {2019: "26 000", 2020: "26 500", 2021: "27 000", 2022: "27 200", 2023: "27 500", 2024: "27 800"}.get(self.y, "28 000")

    def cl(self, n):
        return (f"la cláusula {n} de ISO/IEC 27701:2025" if self.nueva
                else f"la cláusula {n} de ISO/IEC 27001, con los requisitos adicionales de la cláusula 5 de ISO/IEC 27701:2019")

    def ctl(self, c25, c19):
        return c25 if self.nueva else c19


def corta(v):
    may, men = v.split(".")
    return f"{may}.{int(men[0])}" if men[1] == "0" else v


def tabla(cab, filas):
    out = ["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)]
    out += ["| " + " | ".join(str(x) for x in f) + " |" for f in filas]
    return "\n".join(out)


def num(prefijo, c, base=100):
    return f"{prefijo} simulada N.° {base + int(c.f[5:7]) * 7 + int(c.f[8:10]):04d}-{c.y}"


# ------------------------------------------------------------------------------------------------ índices de la historia
AUDS = D.AUDITORIAS
HALS = {h["hal"]: (a, h) for a in AUDS for h in a["hallazgos"]}
VERIF = {}
for _a in AUDS:
    for _i in _a["items"]:
        if _i.get("verifica"):
            VERIF.setdefault(_i["verifica"], []).append((_a, _i))


def audits_del_anio(y):
    return [a for a in AUDS if a["inicio"][:4] == str(y)]


def persona(uid, fecha):
    import csv
    filas = {int(r["id"]): r for r in csv.DictReader((AQUI.parent / "bd_pims_unsa" / "BD-PIMS-UNSA_semilla_usuarios_cargos_CAP.csv").open(encoding="utf-8"))}
    r = filas[uid]
    cargo = r["cargo_2019_2021"] if fecha < "2022-01-01" and r["cargo_2019_2021"] != "—" else r["cargo_desde_2022"]
    if cargo == "—":
        cargo = r["cargo_2019_2021"]
    return f"{r['nombres']} {r['apellidos']}, {cargo}"


# ------------------------------------------------------------------------------------------------ documentos
def d01(c, v):
    nube = c.f >= "2020-09-01"
    ce = [("CE-1", f"Ley N.° 29733 de Protección de Datos Personales y su reglamento ({c.reg})", "Obligaciones de información, consentimiento y atención de derechos"),
          ("CE-2", "Supervisión de la autoridad nacional de protección de datos", "Posibles fiscalizaciones y sanciones")]
    ce.append(("CE-3", "Uso creciente de servicios en la nube por proveedores de software académico" if nube else "Proveedores de software académico con acceso a datos de estudiantes",
               "Transferencias de datos y contratos con encargados"))
    ce.append(("CE-4", "Aumento de ataques de suplantación (phishing) contra cuentas institucionales" + (" y trabajo remoto" if "2020" <= c.f[:4] <= "2021" else ""),
               "Riesgo de acceso no autorizado a datos de estudiantes"))
    ce.append(("CE-5", "Requisitos de licenciamiento y acreditación universitaria", "Exigencia de registros confiables de estudiantes y docentes"))
    presupuesto = {1: "S/ 60 000", 2: "S/ 120 000", 3: "S/ 160 000"}[int(v[0])] if not c.nueva else "S/ 180 000"
    ci = [("CI-1", "14 facultades y 52 escuelas profesionales con sistemas heterogéneos", "Dificultad para aplicar criterios comunes"),
          ("CI-2", f"Sistema académico central administrado por la {c.ti}", f"Concentración de datos de unos {c.cifra} estudiantes"),
          ("CI-3", "Rotación de personal administrativo contratado", "Necesidad de capacitación continua"),
          ("CI-4", f"Presupuesto anual asignado al PIMS: {presupuesto} (simulado)", "Recursos limitados para herramientas"),
          ("CI-5", "Cultura de privacidad incipiente en las unidades académicas", "Riesgo de incumplimiento por desconocimiento")]
    tablas = ("los controles de la Tabla A.1, y los tratamientos como encargado, los de la Tabla A.2 de ISO/IEC 27701:2025" if c.nueva
              else "los controles del Anexo A, y los tratamientos como encargado, los del Anexo B de ISO/IEC 27701:2019")
    procesos = ["Admisión (postulantes).", "Matrícula y registro académico" + (" (incluye las aulas virtuales)." if nube else "."),
                "Bienestar universitario (incluye datos de salud y socioeconómicos).", "Gestión de personal docente y administrativo."]
    if c.f >= "2022-08-15":
        procesos.append("Gestión de la investigación (registro de proyectos, investigadores y participantes).")
    procesos += ["Bolsa de trabajo y seguimiento de egresados.", "Exámenes del Centro de Idiomas para instituciones en convenio (rol de encargado)."]
    ubic = f"campus de Ciencias Sociales, Ingenierías y Biomédicas (Arequipa) y el centro de datos de la {c.ti_s}"
    if nube:
        ubic += "; servicios en la nube contratados (aulas virtuales" + (" y correo institucional" if c.f >= "2024-03-01" else "") + ")"
    return f"""## 1. Propósito

Describir el contexto de la Universidad en relación con la privacidad, las partes interesadas y el alcance del PIMS, según {c.cl("4.1 a 4.4")}.

## 2. Cuestiones externas

{tabla(["N.°", "Cuestión", "Efecto en el PIMS"], ce)}

## 3. Cuestiones internas

{tabla(["N.°", "Cuestión", "Efecto en el PIMS"], ci)}

## 4. Rol de la Universidad en el tratamiento de datos personales

- **Responsable del tratamiento:** para los datos de postulantes, estudiantes, egresados, docentes, personal administrativo y visitantes, porque la Universidad decide las finalidades y los medios.
- **Encargado del tratamiento:** cuando el Centro de Idiomas procesa resultados de exámenes por encargo de instituciones educativas en convenio, que deciden las finalidades.
- Cuando actúa en ambos roles, cada uno se gestiona por separado: los tratamientos como responsable siguen {tablas}. El registro de actividades de tratamiento (SIM-PIMS-09) indica el rol en cada caso.

## 5. Partes interesadas y sus requisitos

{tabla(["Parte interesada", "Requisitos relevantes", "¿Se aborda en el PIMS?"], [
        ("Estudiantes y postulantes (titulares)", "Información clara, atención de derechos ARCO, seguridad de sus datos", "Sí"),
        ("Docentes y personal administrativo (titulares)", "Confidencialidad de datos laborales y de salud", "Sí"),
        ("Autoridad nacional de protección de datos", "Cumplimiento de la Ley N.° 29733", "Sí"),
        ("Proveedores de software (encargados)", "Contratos claros y canal de coordinación", "Sí"),
        ("Instituciones en convenio (clientes del Centro de Idiomas)", "Tratar los datos solo según sus instrucciones", "Sí"),
        ("Padres de familia y apoderados", "Información sobre el uso de datos de estudiantes menores de edad", "Sí"),
        ("Superintendencia de educación universitaria", "Información veraz para licenciamiento", "No: se atiende con el sistema de gestión de calidad")])}

## 6. Alcance del PIMS

**Incluye** el tratamiento de datos personales en los siguientes procesos:

{chr(10).join(f"{n}. {p}" for n, p in enumerate(procesos, 1))}

**Ubicaciones:** {ubic}.

**Exclusiones:** investigación clínica con seres humanos, que se gestiona con el comité de ética y su propio protocolo de datos. Justificación: tiene una regulación específica y un responsable distinto.

**Interfaces:** sistema de gestión de calidad universitario; procesos de tecnologías de la información de la {c.ti_s}.

Para definir el alcance se consideraron las cuestiones de las secciones 2 y 3 y los requisitos de la sección 5.

## 7. Sistema de gestión

La Universidad establece, implementa, mantiene y mejora continuamente el PIMS. Sus procesos e interacciones se describen en el mapa de procesos del PIMS (anexo 1, simulado): planificación (riesgos y objetivos), operación (tratamientos y atención de derechos), apoyo (capacitación y control documental) y evaluación (indicadores, auditoría interna y revisión por la dirección).

## 8. Revisión

Este documento se revisa una vez al año o cuando cambien de forma significativa las cuestiones o las partes interesadas.
"""


def d02(c, v):
    compromisos = [f"- **Cumplir los requisitos aplicables:** la Ley N.° 29733 y su reglamento ({c.reg}), las obligaciones contractuales asumidas con instituciones en convenio y los requisitos de {c.ed}.",
                   f"- **Fijar objetivos de privacidad** anuales, coherentes con esta política, que se aprueban en el {c.com} y se publican en SIM-PIMS-06.",
                   "- **Proporcionar los recursos** necesarios para el PIMS dentro del presupuesto institucional.",
                   "- **Integrar la privacidad** en los procesos académicos y administrativos desde su diseño."]
    if not c.nueva:  # S-02: la v3.1 omite el compromiso de mejora continua
        compromisos.append("- **Mejorar continuamente** el PIMS con los resultados de las auditorías, la revisión por la dirección y las acciones correctivas.")
    return f"""## 1. Declaración

La Universidad Nacional de San Agustín de Arequipa trata datos personales de postulantes, estudiantes, egresados, docentes, personal administrativo y visitantes para cumplir su misión de formación, investigación y extensión. Esta política establece los principios con los que la Universidad protege la privacidad de esas personas.

## 2. Alcance

Se aplica a todas las unidades académicas y administrativas, al personal, a los estudiantes que colaboran en labores administrativas y a los proveedores que tratan datos personales por encargo de la Universidad, dentro del alcance definido en SIM-PIMS-01.

## 3. Principios

1. **Legalidad y finalidad:** los datos se tratan solo para finalidades determinadas, explícitas y lícitas.
2. **Proporcionalidad:** se recogen solo los datos necesarios.
3. **Calidad:** los datos se mantienen exactos y actualizados.
4. **Seguridad:** se aplican medidas técnicas y organizativas proporcionales al riesgo.
5. **Transparencia:** se informa a los titulares sobre el tratamiento.
6. **Derechos:** se atienden las solicitudes de acceso, rectificación, cancelación, oposición y portabilidad (ARCO-P) según el procedimiento SIM-PIMS-10.

## 4. Compromisos de la alta dirección

La alta dirección de la Universidad se compromete a:

{chr(10).join(compromisos)}

## 5. Responsabilidades

- **Rectorado:** aprueba los recursos del PIMS.
- **{c.com_s}:** supervisa la aplicación de esta política.
- **{c.coord_s}:** coordina el PIMS y asesora a las unidades.
- **Jefes de unidad:** aplican la política en sus procesos.
- **Personal y estudiantes:** cumplen la política y reportan incidentes a la {c.coord_s}.

## 6. Incumplimiento

El incumplimiento de esta política puede dar lugar a medidas disciplinarias según el reglamento interno de la Universidad y a las responsabilidades que establezca la ley.

## 7. Difusión

- Se publica en el portal de transparencia y en la intranet institucional.
- Se comunica a todo el personal por correo institucional y en la inducción de nuevos trabajadores.
- Se entrega a los proveedores que tratan datos por encargo, junto con su contrato.

## 8. Revisión

La {c.coord_s} revisa esta política cada dos años o cuando haya cambios legales u organizacionales relevantes, y propone las modificaciones al Consejo Universitario.

**Contacto:** {c.coord_u} — {c.mail}
"""


def d03(c, v):
    duenos = ("Directores y jefes de Admisión, Servicios Académicos, Salud y Psicopedagogía, Recursos Humanos, Investigación, "
              "Desarrollo Estudiantil, del Egresado y Graduado, y del Centro de Idiomas") if c.f >= "2022-01-01" else \
             "Directores de Admisión, Formación Académica, Bienestar Universitario, Recursos Humanos, Desarrollo Estudiantil y del Centro de Idiomas"
    filas = [("Alta dirección", "Rector(a) y vicerrectores académico y de investigación", "Aprobar la política, los objetivos y los recursos del PIMS; presidir la revisión por la dirección", "Aprobar o rechazar presupuestos y cambios estructurales")]
    if v.startswith("1"):
        filas += [(c.com, f"Director General de Administración (preside), jefe de la OUIS, jefa de Asesoría Legal, jefa de la {c.cal}", "Supervisar el SGSI y el PIMS, aprobar la metodología de riesgos y la declaración de aplicabilidad", "Requerir información a cualquier unidad"),
                  ("Jefe de la OUIS — coordinador del PIMS", persona(1, c.f) + " (persona simulada)", "Coordinar el SGSI y el PIMS; **implementar los controles técnicos de seguridad**; mantener el registro de actividades de tratamiento; **informar a la alta dirección sobre el desempeño del PIMS**", "Bloquear accesos y cuentas comprometidas")]
    elif v.startswith("2"):
        filas += [(c.com, "Director General de Administración (preside), jefe de la OTI, oficial de datos personales, jefa de Asesoría Jurídica", "Supervisar el PIMS, aprobar la metodología de riesgos y la declaración de aplicabilidad, hacer seguimiento a los objetivos", "Requerir información a cualquier unidad"),
                  ("Oficial de datos personales (por encargo)", persona(2, c.f) + " (persona simulada), **por encargo y a tiempo parcial**, sin personal ni presupuesto propios (Resolución Rectoral simulada N.° 0915-2022-R)", "Asegurar que el PIMS cumple los requisitos de ISO/IEC 27701:2019; coordinar la evaluación de riesgos; mantener el registro de actividades de tratamiento; atender las solicitudes ARCO-P; **informar a la alta dirección sobre el desempeño del PIMS**", "Proponer al comité la suspensión de un tratamiento de riesgo alto"),
                  ("Jefe de la OTI", persona(1, c.f) + " (persona simulada)", "Implementar los controles técnicos de seguridad; gestionar los incidentes de seguridad", "Bloquear accesos y cuentas comprometidas")]
    else:
        presi = "Director General de Administración (preside), jefe de la OTI, jefa de la OPDP, jefa de Asesoría Jurídica" + (", un decano rotativo" if c.nueva else "")
        informe = "" if c.nueva else "; **informar a la alta dirección sobre el desempeño del PIMS**"  # S-03
        filas += [(c.com, presi, "Supervisar el PIMS, aprobar la metodología de riesgos y la declaración de aplicabilidad, hacer seguimiento a los objetivos", "Requerir información a cualquier unidad"),
                  ("Jefa de la Oficina de Protección de Datos Personales (Oficial de Datos Personales)", "Ing. " + persona(3, c.f).split(",")[0] + " (persona simulada)", f"**Asegurar que el PIMS cumple los requisitos de {c.ed}**; coordinar la evaluación de riesgos; mantener el registro de actividades de tratamiento; atender las solicitudes ARCO-P; administrar la plataforma PIMS{informe}", "Detener un tratamiento que represente un riesgo alto hasta que el CPSI decida"),
                  ("Jefe de la OTI", "Ing. " + persona(1, c.f).split(",")[0] + " (persona simulada)", "Implementar los controles técnicos de seguridad; gestionar incidentes de seguridad", "Bloquear accesos y cuentas comprometidas")]
    filas += [("Dueños de proceso", duenos, "Aplicar los controles en sus procesos; ser dueños de los riesgos de sus procesos", "Aceptar riesgos de nivel bajo y medio de su proceso"),
              ("Asesor legal", c.aj, "Interpretar la normativa de protección de datos; revisar contratos con encargados", "Emitir opinión legal vinculante para contratos"),
              ("Personal y estudiantes colaboradores", "Todos", "Cumplir la política y los procedimientos; reportar incidentes", "—")]
    roles_plataforma = (f"- Los roles están configurados en la plataforma PIMS como «Administrador» ({c.coord_s}) y «Editor» (dueños de proceso)."
                        if c.f >= "2022-01-01" else "- Los permisos del repositorio documental los administra la OUIS.")
    return f"""## 1. Propósito

Asignar las responsabilidades y autoridades de los roles relevantes del PIMS, según {c.cl("5.3")}.

## 2. Roles

{tabla(["Rol", "Quién lo ejerce (simulado)", "Responsabilidades", "Autoridad"], filas)}

## 3. Comunicación de los roles

- La resolución de designación se publicó en la intranet el {c.f}.
- Cada dueño de proceso recibió por correo institucional la descripción de su rol.
{roles_plataforma}

## 4. Actualización

La {c.coord_s} actualiza este documento cuando cambian las personas designadas o la estructura organizacional.
"""


def d04(c, v):
    anexos = ""
    if c.f >= "2020-09-15":
        anexos += f"""
## Anexo 1. Evaluación de impacto en la privacidad del tratamiento de datos de salud (Bienestar)

Resumen de la evaluación aprobada el 2020-09-15{" y actualizada en 2022" if c.f >= "2022-08-15" else ""} ({c.ctl("A.1.2.6", "A.7.2.5")}): finalidad y necesidad del tratamiento de datos de salud y socioeconómicos, riesgos para los titulares (exposición de datos sensibles, discriminación), medidas (acceso restringido al personal de salud, archivo con llave, consentimiento expreso) y riesgo residual medio aceptado por el {c.com_s}.
"""
    if c.f >= "2025-02-28":
        anexos += """
## Anexo 2. Riesgos de privacidad del correo institucional en la nube

Evaluación hecha tras la migración del correo a un servicio en la nube (2024-03) y el incidente INC-2024-001: buzones compartidos mal configurados (R-01 del periodo 2025, nivel medio), transferencia de datos al proveedor (contrato de encargo vigente) y controles de configuración revisados cada semestre por la OTI.
"""
    return f"""## 1. Propósito

Definir cómo se identifican, analizan y evalúan los riesgos de privacidad de los tratamientos de datos personales de la Universidad, según {c.cl("6.1.2")}.

## 2. Cuándo se evalúa

- Una vez al año, en el periodo de riesgos definido en la plataforma PIMS (periodo {c.y}: abril a junio).
- Cuando se planifique un tratamiento nuevo o un cambio significativo en uno existente.
- Después de un incidente de seguridad o privacidad de nivel alto.

## 3. Identificación

1. Para cada actividad del registro de tratamientos (SIM-PIMS-09) se identifican los riesgos para la **privacidad de los titulares** y los riesgos de **seguridad de la información**.
2. Se usan como referencia los catálogos de amenazas y vulnerabilidades de la plataforma PIMS.
3. Cada riesgo tiene un **dueño**: el dueño del proceso al que pertenece el tratamiento (ver SIM-PIMS-03).

## 4. Análisis

Cada riesgo se analiza con dos dimensiones, en la escala de 1 a 4 de la matriz 4×4 activa en la plataforma PIMS:

**Consecuencia:** se valora el mayor de dos efectos:

{tabla(["Nivel", "Para la Universidad", "Para los titulares"], [
        ("1 Leve", "Sin impacto legal ni reputacional", "Molestia menor, reversible"),
        ("2 Moderada", "Reclamo individual; costo menor", "Pérdida de tiempo o de control sobre sus datos"),
        ("3 Grave", "Procedimiento sancionador posible; impacto reputacional local", "Daño económico, discriminación o exposición de datos sensibles"),
        ("4 Muy grave", "Sanción probable; impacto nacional", "Daño a la integridad física, psicológica o patrimonial difícil de revertir")])}

**Probabilidad:** 1 Rara (menos de una vez en 5 años), 2 Posible (una vez en 2 a 5 años), 3 Probable (una vez al año), 4 Casi segura (varias veces al año). Se estima con datos de incidentes previos y la opinión del dueño del proceso, no con supuestos del peor caso.

**Nivel de riesgo** = Consecuencia × Probabilidad (1 a 16).

## 5. Evaluación y criterios de aceptación

{tabla(["Nivel", "Rango", "Criterio", "Quién acepta"], [
        ("Bajo", "1–3", "Aceptable sin tratamiento adicional", "Dueño del proceso"),
        ("Medio", "4–6", "Aceptable con controles existentes y seguimiento", "Dueño del proceso"),
        ("Alto", "8–9", "Requiere tratamiento en el periodo", c.com_s),
        ("Extremo", "12–16", "Requiere tratamiento inmediato; puede suspenderse el tratamiento", f"{c.com_s} y Rectorado")])}

Los riesgos se comparan con estos criterios y se **priorizan** por nivel; ante el mismo nivel, primero los que afectan datos sensibles.

## 6. Coherencia de los resultados

Para que evaluaciones repetidas den resultados coherentes y comparables:

- se usan siempre la misma escala, la misma matriz y las mismas definiciones;
- la {c.coord_s} revisa en una sesión de calibración las valoraciones de todos los dueños de proceso antes de cerrar el periodo;
- los cambios a esta metodología se aplican al periodo siguiente, nunca a uno en curso.

## 7. Registros

Los resultados de cada periodo se conservan en el módulo de Riesgos de la plataforma PIMS (evaluación, matriz y tratamiento) y en el informe de evaluación de riesgos del periodo, firmado por la {c.coord_s}.
{anexos}"""


NIVEL = lambda p: "Extremo" if p >= 12 else ("Alto" if p >= 8 else ("Medio" if p >= 4 else "Bajo"))


def d05(c, v):
    if c.nueva:
        return D05_V31
    riesgos = [r for r in D.RIESGOS if r[0] == c.y] or [r for r in D.RIESGOS if r[0] == c.y - 1]
    filas = [(f"{r[1]} {r[2]}", f"{NIVEL(r[4] * r[5])} ({r[4] * r[5]})", r[3], "Mitigar") for r in riesgos]
    if c.f < "2020-09-01":
        encargo = "No hay proveedores en la nube con datos personales en el alcance."
    elif c.f < "2021-04-05":
        encargo = "**R-03:** la plataforma de aulas virtuales adoptada en 2020-04 trata datos fuera del país **sin contrato de encargo**; Asesoría Legal prepara el contrato."
    elif c.f < "2022-08-15":
        encargo = "**R-03:** el 2021-03-30 se firmó la adenda de encargo con el proveedor de aulas virtuales, que cubre **solo la Escuela de Posgrado**; falta extenderla a las facultades."
    elif c.f < "2023-08-31":
        encargo = "Adenda de encargo de aulas virtuales: **6 de 14 facultades** siguen pendientes de firma."
    elif c.f < "2025-02-01":
        encargo = "Adendas de encargo de aulas virtuales firmadas con las **14 facultades** (2023-06-20)."
    else:
        encargo = "**R-02:** en 2025-02 se cambió de proveedor de aulas virtuales; **el nuevo proveedor opera sin contrato de encargo** porque el contrato anterior no se trasladó."
    if c.f >= "2023-08-31":
        soa = [("A.7.2.1 Finalidad", "Sí", "Requisito legal", "Sí"), ("A.7.2.5 Evaluación de impacto", "Sí", "Datos sensibles de Bienestar", "Sí"),
               ("A.7.2.6 Contratos con encargados", "Sí", "Proveedores en la nube", "Parcial"),
               ("ISO/IEC 27001:2022 5.24 Planificación de incidentes", "Sí", "Procedimiento SIM-PIMS-11", "Sí"),
               ("ISO/IEC 27001:2022 8.5 Autenticación segura", "Sí", "Acceso al sistema académico", "Parcial (doble factor postergado)")]
        nota = "Controles de ISO/IEC 27701:2019 (anexos A y B) y de ISO/IEC 27001:2022 (anexo A), según el plan de transición de 2023."
    else:
        soa = [("A.7.2.1 Finalidad", "Sí", "Requisito legal", "Sí"), ("A.7.2.5 Evaluación de impacto", "Sí", "Datos sensibles de Bienestar", "Sí" if c.f >= "2020-09-15" else "No"),
               ("A.7.2.6 Contratos con encargados", "Sí", "Proveedores de software", "Parcial"),
               ("ISO/IEC 27001:2013 A.16.1.1 Responsabilidades en incidentes", "Sí", "Procedimiento SIM-PIMS-11", "Sí"),
               ("ISO/IEC 27001:2013 A.9.4.2 Inicio de sesión seguro", "Sí", "Acceso al sistema académico", "Sí (contraseña)")]
        nota = "Controles de ISO/IEC 27701:2019 (anexos A y B) y de ISO/IEC 27001:2013 (anexo A)."
    return f"""## 1. Propósito

Documentar el tratamiento de los riesgos de privacidad del periodo {c.y}, los controles seleccionados y la declaración de aplicabilidad, según {c.cl("6.1.3 y 8.3")}.

## 2. Resultado de la evaluación (periodo {c.y})

La evaluación del periodo {c.y} (SIM-PIMS-04) identificó los riesgos de la tabla siguiente como prioritarios; los demás son de nivel medio o bajo y se aceptan con seguimiento.

## 3. Opciones de tratamiento y controles

{tabla(["Riesgo", "Nivel", "Dueño", "Opción"], filas)}

**Contratos con encargados:** {encargo}

## 4. Programa de seguridad de la información

La Universidad aplica el programa de seguridad de la información de la {c.ti_s} («Plan de seguridad de TI {c.y}», simulado).

## 5. Declaración de aplicabilidad (extracto)

{tabla(["Control", "¿Aplica?", "Justificación", "¿Implementado?"], soa)}

{nota} La declaración completa se mantiene en la {c.plataforma}.

## 6. Aprobación

Plan aprobado por el {c.com} y aceptado por los dueños de riesgo, incluido el riesgo residual ({num("Acta", c)}-{c.com_s}).
"""


D05_V31 = """## 1. Propósito

Documentar el tratamiento de los riesgos de privacidad del periodo 2026, los controles seleccionados y la declaración de aplicabilidad, según las cláusulas 6.1.3 y 8.3 de ISO/IEC 27701:2025.

## 2. Resultado de la evaluación (periodo 2026)

La evaluación del periodo abril–junio 2026 (SIM-PIMS-04) identificó 24 riesgos: 2 extremos, 6 altos, 10 medios y 6 bajos.

## 3. Opciones de tratamiento y controles

| Riesgo | Nivel | Dueño | Opción | Controles seleccionados (ISO/IEC 27701:2025) | Responsable | Plazo | Avance al 2026-10-15 |
|---|---|---|---|---|---|---|---|
| R-01 Acceso no autorizado al sistema académico por credenciales robadas | Extremo (12) | Director de Servicios Académicos | Mitigar | A.3.8 Gestión de identidades, A.3.23 Autenticación segura (doble factor) | Jefe de la OTI | 2026-09-30 | 100 % |
| R-02 Fichas socioeconómicas en papel sin resguardo en Bienestar | Extremo (12) | Jefa de la Unidad de Salud y Psicopedagogía | Mitigar | A.3.14 Protección de registros, A.1.4.9 Eliminación | Jefa de la Unidad de Salud y Psicopedagogía | 2026-12-15 | 40 % |
| R-03 Proveedor de la plataforma de aulas virtuales sin contrato de encargo | Alto (9) | Director de Servicios Académicos | Mitigar | A.1.2.7 Contratos con encargados, A.3.10 Seguridad en acuerdos con proveedores | Asesoría Jurídica | 2026-11-30 | 60 % |
| R-04 Conservación indefinida de datos de la bolsa de trabajo | Alto (8) | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | Mitigar | A.1.4.8 Conservación, A.1.4.6 Eliminación al final del tratamiento | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2026-12-31 | 10 % |
| R-05 Envío de listas de notas por correo sin cifrar | Alto (8) | Decanos | Mitigar | A.1.4.10 Controles de transmisión, A.3.26 Criptografía | Jefe de la OTI | 2026-10-31 | 75 % |
| R-06 Publicación de resultados de admisión con DNI completo | Alto (9) | Directora de Admisión | Mitigar | A.1.4.2 Limitar la recolección, A.1.4.3 Limitar el tratamiento | Directora de Admisión | 2026-08-31 | 100 % |
| R-07 a R-24 | Medio o bajo | Varios | Aceptar con seguimiento | Controles existentes | Dueños de proceso | — | — |

Los controles se determinaron a partir de la evaluación de riesgos y se compararon con el Anexo A de ISO/IEC 27701:2025 para verificar que no se omitiera ninguno necesario. Para implementarlos se consideró la guía del Anexo B.

## 4. Programa de seguridad de la información

La Universidad aplica el programa de seguridad de la información de la OTI («Plan de seguridad de TI 2026», simulado), que abarca la gestión de riesgos de seguridad, políticas, organización, seguridad del personal, gestión de activos, control de acceso, seguridad de las operaciones y de las redes, desarrollo seguro, proveedores, incidentes, continuidad, revisiones de seguridad, criptografía y seguridad física.

## 5. Declaración de aplicabilidad (extracto)

| Control | ¿Aplica? | Justificación | ¿Implementado? |
|---|---|---|---|
| A.1.2.2 Identificar y documentar la finalidad | Sí | Requisito legal y del registro de tratamientos | Sí |
| A.1.2.6 Evaluación de impacto en la privacidad | Sí | Tratamientos de datos sensibles en Bienestar | Parcial |
| A.1.2.7 Contratos con encargados | Sí | Uso de proveedores en la nube (R-03) | Parcial |
| A.1.3.11 Decisiones automatizadas | No | La Universidad no toma decisiones basadas únicamente en tratamiento automatizado; la admisión incluye revisión humana de resultados | — |
| A.1.5.2 Base para transferencias entre jurisdicciones | Sí | El proveedor de aulas virtuales aloja datos fuera del país | Parcial |
| A.2.x Controles para encargados | Sí | Rol de encargado en el Centro de Idiomas (ver SIM-PIMS-01) | Parcial |
| A.3.23 Autenticación segura | Sí | Riesgo R-01 | Sí |

La declaración completa, con los 78 controles del Anexo A de ISO/IEC 27701:2025, se mantiene en la pestaña «Anexo A» de la Matriz de Brecha de la plataforma PIMS (atiende HAL-2025-E01).

## 6. Riesgo residual

Después del tratamiento se estima que R-01, R-05 y R-06 quedan en nivel medio, y R-02, R-03 y R-04 en nivel alto hasta completar sus acciones.

> Nota de la OPDP: el plan se presentó al CPSI el 2026-07-20. La firma de los dueños de riesgo y la aceptación del riesgo residual se programaron para la siguiente sesión del comité.

## 7. Seguimiento

La OPDP actualiza el avance de cada acción en el módulo de Riesgos de la plataforma PIMS y lo informa al CPSI cada trimestre.
"""

OBJ_VAL = {2019: (88, 60, 40, 2), 2020: (79, 55, 20, 2), 2021: (92, 68, 45, 1), 2022: (93, 72, 57, 1),
           2023: (95, 78, 100, 1), 2024: (96, 85, 100, 0), 2025: (97, 88, 30, 1)}


def d06(c, v):
    if c.nueva:
        return D06_V31
    y = c.y
    meta2 = "≥ 80 %" if y < 2022 else "≥ 90 %"
    filas = [("OBJ-1", "Atender a tiempo las solicitudes de los titulares", "% de solicitudes ARCO-P respondidas dentro del plazo interno; meta ≥ 95 %", "Seguimiento semanal de plazos", c.coord, f"{y}-12-31"),
             ("OBJ-2", "Capacitar al personal que trata datos personales", f"% del personal objetivo que completó su curso; meta {meta2}", "Programa SIM-PIMS-07", f"Jefe de la {c.rrhh}", f"{y}-11-30"),
             ("OBJ-3", "Formalizar los contratos con encargados", "% de proveedores con contrato de encargo firmado; meta 100 %", "Revisar y firmar adendas", c.jaj, f"{y}-12-31"),
             ("OBJ-4", "Reducir los riesgos extremos de privacidad", "N.° de riesgos en nivel extremo al cierre del periodo; meta 0", "Plan de tratamiento SIM-PIMS-05", c.coord, f"{y}-12-31")]
    linea_base = c.f >= "2024-02-05"
    if linea_base:
        b = OBJ_VAL[2023]
        seg = tabla(["Indicador", "Línea base (2023)", "Fuente", "Frecuencia de medición", "Análisis"], [
            ("OBJ-1", f"{b[0]} %", "Registro de solicitudes ARCO-P", "Mensual", f"Trimestral, en el {c.com_s}"),
            ("OBJ-2", f"{b[1]} %", "Registro de capacitaciones", "Mensual", "Trimestral"),
            ("OBJ-3", f"{b[2]} %", "Registro de contratos", "Trimestral", "Trimestral"),
            ("OBJ-4", f"{b[3]}", "Módulo Riesgos", "Al cierre del periodo", "Anual")])
    else:
        seg = tabla(["Indicador", "Fuente", "Frecuencia de medición", "Análisis"], [
            ("OBJ-1", "Registro de solicitudes ARCO-P", "Mensual", f"Trimestral, en el {c.com_s}"),
            ("OBJ-2", "Registro de capacitaciones", "Mensual", "Trimestral"),
            ("OBJ-3", "Registro de contratos", "Trimestral", "Trimestral"),
            ("OBJ-4", "Registro de riesgos", "Al cierre del periodo", "Anual")])
        seg += "\n\nLos indicadores no tienen todavía una línea base: las metas se fijaron por criterio del comité."
    r = OBJ_VAL[y]
    res = tabla(["Objetivo", "Valor", "Meta", "Estado"], [
        ("OBJ-1", f"{r[0]} %", "≥ 95 %", "En meta" if r[0] >= 95 else "No alcanzado"),
        ("OBJ-2", f"{r[1]} %", meta2, "En meta" if r[1] >= (80 if y < 2022 else 90) else "No alcanzado"),
        ("OBJ-3", f"{r[2]} %", "100 %", "En meta" if r[2] == 100 else "No alcanzado"),
        ("OBJ-4", f"{r[3]}", "0", "En meta" if r[3] == 0 else "No alcanzado")])
    return f"""## 1. Propósito

Establecer los objetivos de privacidad del año {y}, coherentes con la política de privacidad (SIM-PIMS-02), y el plan para lograrlos, según {c.cl("6.2")}. También define cómo se miden (cláusula 9.1).

## 2. Objetivos y plan

{tabla(["N.°", "Objetivo", "Indicador y meta", "Qué se hará", "Responsable", "Plazo"], filas)}

## 3. Seguimiento y medición

{seg}

## 4. Comunicación y actualización

Los objetivos se comunicaron a los dueños de proceso por correo institucional y se revisan cada año.

## 5. Resultado al cierre de {y}

{res}
"""


D06_V31 = """## 1. Propósito

Establecer los objetivos de privacidad del año 2026, coherentes con la política de privacidad (SIM-PIMS-02), y el plan para lograrlos, según la cláusula 6.2 de ISO/IEC 27701:2025. También define cómo se miden, según la cláusula 9.1.

## 2. Objetivos y plan

| N.° | Objetivo | Indicador y meta | Qué se hará | Recursos | Responsable | Plazo |
|---|---|---|---|---|---|---|
| OBJ-1 | Atender a tiempo las solicitudes de los titulares | % de solicitudes ARCO-P respondidas dentro del plazo interno; meta ≥ 95 % | Implementar la mesa de partes digital ARCO-P en la plataforma PIMS | 1 analista de la OPDP | Jefa de la OPDP | 2026-06-30 |
| OBJ-2 | Capacitar al personal que trata datos personales | % del personal objetivo que completó su curso; meta ≥ 90 % | Programa de capacitación SIM-PIMS-07 | S/ 25 000 | Jefe de la Unidad de Recursos Humanos | 2026-11-30 |
| OBJ-3 | Formalizar los contratos con encargados | % de proveedores que tratan datos con contrato de encargo firmado; meta 100 % | Revisar y firmar adendas con cada proveedor | Asesoría Jurídica | — | 2026-12-31 |
| OBJ-4 | Reducir los riesgos extremos de privacidad | N.° de riesgos en nivel extremo al cierre del periodo; meta 0 | Ejecutar el plan de tratamiento SIM-PIMS-05 | Según el plan | — | 2026-12-31 |

Los objetivos consideran los requisitos de la Ley N.° 29733 y los compromisos con instituciones en convenio.

## 3. Seguimiento y medición

| Indicador | Línea base (2025) | Fuente | Frecuencia de medición | Análisis |
|---|---|---|---|---|
| OBJ-1 | 97 % | Módulo Solicitudes ARCO-P de la plataforma PIMS | Mensual | Trimestral, en la sesión del CPSI |
| OBJ-2 | 88 % | Módulo Capacitaciones | Mensual | Trimestral |
| OBJ-3 | 30 % | Registro de contratos de Asesoría Jurídica | Trimestral | Trimestral |
| OBJ-4 | 1 | Módulo Riesgos | Al cierre de cada periodo | Anual, en la revisión por la dirección |

Los valores se registran como metas del Dashboard Ejecutivo de la plataforma PIMS. El CPSI evalúa el desempeño y la eficacia del PIMS con estos resultados y los presenta en la revisión por la dirección (SIM-PIMS-13).

## 4. Comunicación y actualización

Los objetivos se comunicaron a los dueños de proceso por correo institucional el 2026-04-08 y se revisan cada año o cuando cambie la política.

## 5. Avance al 2026-09-30

| Objetivo | Valor | Meta | Estado |
|---|---|---|---|
| OBJ-1 | 97 % | ≥ 95 % | En meta |
| OBJ-2 | 71 % | ≥ 90 % | En riesgo |
| OBJ-3 | 60 % | 100 % | En riesgo |
| OBJ-4 | 1 riesgo extremo | 0 | En riesgo |
"""

ASISTENTES = {"TRN-2019-01": (150, 118), "TRN-2019-02": (25, 19), "TRN-2020-01": (300, 241), "TRN-2021-01": (40, 33),
              "TRN-2022-01": (20, 17), "TRN-2023-01": (160, 131), "TRN-2024-01": (170, 149), "TRN-2024-02": (45, 42),
              "TRN-2024-03": (25, 23), "TRN-2025-01": (60, 55), "TRN-2025-02": (20, 19)}


def d07(c, v):
    if c.nueva:
        return D07_V31
    examen = "2024-03-15" <= c.f
    cursos = [t for t in D.CAPACITACIONES if t[0][4:8] == str(c.y)] or [t for t in D.CAPACITACIONES if t[0][4:8] == str(c.y - 1)]
    filas = [(t[2], t[1], "Virtual" if t[1] == "Todas" else "Presencial", f"{t[5]} a {t[6]}", ASISTENTES.get(t[0], (0, 0))[0],
              ASISTENTES.get(t[0], (0, 0))[1], f"Sí (nota mínima {int(t[4])})" if t[4] else "No") for t in cursos]
    if examen:
        eficacia = ("Cada curso incluye un examen en la plataforma con nota mínima de 70. Quien no aprueba repite el curso. "
                    "Tres meses después, el jefe inmediato evalúa si el trabajador aplica lo aprendido (eficacia de la acción) "
                    "y el resultado se informa al comité (atiende HAL-2023-001).")
    else:
        eficacia = ("Cada curso registra la asistencia y emite una constancia de participación. Solo se registra la asistencia: "
                    "no se toma examen ni se evalúa después si la capacitación logró la competencia.")
    return f"""## 1. Propósito

Asegurar que el personal que trata datos personales tenga la competencia necesaria y conozca sus obligaciones, según {c.cl("7.2 y 7.3")}.

## 2. Competencias requeridas por perfil

{tabla(["Perfil", "Competencia requerida", "Cómo se acredita"], [
        (c.coord, "Formación en protección de datos y gestión de sistemas", "Título y certificados en el legajo"),
        ("Personal de Admisión y de registro académico", "Tratamiento de datos de estudiantes; atención de solicitudes ARCO-P", "Curso «Privacidad en la gestión académica» (8 h)"),
        ("Personal de Bienestar", "Tratamiento de datos sensibles (salud y socioeconómicos)", "Curso «Datos sensibles» (6 h)"),
        (f"Personal de la {c.ti_s}", "Seguridad de la información aplicada a datos personales", "Curso «Seguridad de datos personales» (12 h)"),
        ("Todo el personal", "Conocimiento de la política de privacidad", "Inducción virtual (1 h)")])}

## 3. Acciones de capacitación {c.y}

{tabla(["Curso", "Público", "Modalidad", "Fechas", "Participantes previstos", "Asistentes", "Examen"], filas)}

{eficacia}

## 4. Concienciación

Campaña anual de difusión de la política de privacidad por correo institucional e intranet: dónde consultarla, cómo contribuye cada trabajador y las consecuencias de no cumplirla.

## 5. Registros

Los registros de asistencia{", las notas" if examen else ""} y las constancias se conservan en {"el módulo de Capacitaciones de la plataforma PIMS" if c.f >= "2022-01-01" else f"la {c.rrhh}"} durante la relación laboral y cinco años después.
"""


D07_V31 = """## 1. Propósito

Asegurar que el personal que trata datos personales tenga la competencia necesaria y conozca sus obligaciones, según las cláusulas 7.2 y 7.3 de ISO/IEC 27701:2025.

## 2. Competencias requeridas por perfil

| Perfil | Competencia requerida | Cómo se acredita |
|---|---|---|
| Oficial de Protección de Datos | Formación en protección de datos y gestión de sistemas; 2 años de experiencia | Título y certificados en el legajo |
| Personal de Servicios Académicos y Admisión | Tratamiento de datos de estudiantes; atención de solicitudes ARCO-P | Curso «Privacidad en la gestión académica» (8 h) completado |
| Personal de Bienestar | Tratamiento de datos sensibles (salud y socioeconómicos) | Curso «Datos sensibles» (6 h) completado |
| Personal de la OTI | Seguridad de la información aplicada a datos personales | Curso «Seguridad de datos personales» (12 h) completado |
| Todo el personal | Conocimiento de la política de privacidad | Inducción virtual (1 h) |

## 3. Acciones de capacitación 2026

| Curso | Público | Modalidad | Fecha | Participantes previstos | Asistentes al 2026-09-30 |
|---|---|---|---|---|---|
| Inducción en privacidad | Todo el personal nuevo | Virtual (plataforma PIMS) | Permanente | 180 | 152 |
| Privacidad en la gestión académica | Servicios Académicos y Admisión | Presencial | 2026-05-14 | 45 | 41 |
| Datos sensibles | Bienestar | Presencial | 2026-06-11 | 20 | 18 |
| Seguridad de datos personales | OTI | Virtual | 2026-07-02 | 25 | 12 |

Cada curso registra la asistencia en el módulo de Capacitaciones de la plataforma PIMS y emite un certificado de participación. En 2026 no se toman exámenes ni se evalúa después si la capacitación mejoró el desempeño: se considera suficiente la asistencia completa al curso.

## 4. Concienciación

La campaña «Tus datos, nuestra responsabilidad» (mayo a octubre de 2026) difunde mensualmente:

- la política de privacidad y dónde consultarla;
- cómo contribuye cada trabajador a proteger los datos y los beneficios de hacerlo bien;
- las consecuencias de no cumplir la política: riesgos para los titulares, sanciones a la Universidad y medidas disciplinarias.

Medios: correo institucional, fondos de pantalla en las computadoras de la Universidad y afiches en las oficinas de atención.

## 5. Brechas de competencia

Cuando un trabajador no completa el curso, lo repite en la siguiente edición. Si el puesto exige la competencia de inmediato, el jefe asigna temporalmente a otro trabajador capacitado.

## 6. Registros

Los registros de asistencia y los certificados se conservan en el módulo de Capacitaciones de la plataforma PIMS durante la relación laboral y cinco años después.
"""


def d08(c, v):
    historial = c.f >= "2020-07-10"
    ident = "código (SIM-PIMS-NN), título, versión, fecha, autor, revisor y aprobador" + (", y una tabla de **historial de cambios**" if historial else "")
    rep = (f"el módulo Gestión Documental del {c.plataforma}" if c.f >= "2022-01-01" else f"el {c.plataforma} (carpeta compartida con permisos por unidad)")
    acceso = ("el acceso se otorga por rol (Administrador, Editor, Lector); cada acceso y descarga queda en la bitácora de seguridad de la plataforma"
              if c.f >= "2022-01-01" else "el acceso a la carpeta lo otorga la OUIS a pedido del jefe de cada unidad")
    return f"""## 1. Propósito

Establecer cómo se crean, aprueban, distribuyen, protegen, modifican, conservan y eliminan los documentos y registros del PIMS, según {c.cl("7.5")}.

## 2. Información documentada del PIMS

La lista maestra de documentos del PIMS se mantiene en {rep}. Incluye la información documentada que exige {c.ed} y la que la Universidad considera necesaria (procedimientos de ARCO-P y de incidentes, registro de actividades de tratamiento y contratos con encargados).

## 3. Creación y actualización

1. **Identificación:** cada documento lleva un encabezado con {ident}.
2. **Formato:** se redacta en español, en la plantilla institucional, y se publica en PDF.
3. **Revisión y aprobación:** el autor envía el borrador al revisor y el aprobador lo firma. Solo un documento aprobado pasa al estado «Vigente».

{tabla(["Tipo de documento", "Revisa", "Aprueba"], [("Política", c.com_s, "Consejo Universitario"),
        ("Metodologías, planes y procedimientos", c.coord, c.com_s), ("Registros y formatos", "Dueño del proceso", c.coord)])}

## 4. Control

- **Disponibilidad:** los documentos vigentes se consultan en {rep}; la versión impresa no está controlada.
- **Protección y acceso:** {acceso}.
- **Almacenamiento y preservación:** los archivos se guardan en el servidor de la {c.ti_s} con copia de seguridad diaria.
- **Control de cambios:** cada archivo nuevo crea una versión numerada (versión mayor por ciclo trienal; menor por revisión anual); las versiones anteriores no se editan ni se eliminan.
- **Conservación y disposición:** los documentos obsoletos se conservan cinco años y luego se eliminan con acta de la {c.coord_s}.
- **Documentos externos:** las normas y leyes aplicables (Ley N.° 29733, {c.reg}, {c.ed}) se registran en la lista maestra con la categoría «Externo».

## 5. Registros

Los registros del PIMS (asistencias, solicitudes ARCO-P, incidentes, auditorías) se protegen contra modificaciones{" con la bitácora de seguridad de la plataforma" if c.f >= "2022-01-01" else ""}.
"""


def d09(c, v):
    plazo06 = "—" if (c.f < "2020-03-20" or c.nueva) else "5 años desde el último contacto"  # HAL-2019-001 / S-08
    nube = c.f >= "2020-09-01"
    ctl = c.ctl("A.1.2.9", "A.7.2.8")
    filas = [("RAT-01", "Admisión", "Responsable", "Postulantes", "Identificación, contacto, colegio de procedencia, notas del examen", "Seleccionar a los ingresantes", "Ejercicio de funciones públicas (Ley Universitaria)", "Ninguno", "No", "5 años después del proceso" if c.f >= "2020-03-20" else "—"),
             ("RAT-02", "Matrícula y registro académico", "Responsable", "Estudiantes", "Identificación, contacto, historial académico", "Gestionar la vida académica y emitir grados", "Ejercicio de funciones públicas", "Superintendencia de educación universitaria (grados)", "No", "Permanente (historial académico, por obligación legal)"),
             ("RAT-03", "Bienestar universitario", "Responsable", "Estudiantes", "Datos de salud y socioeconómicos (sensibles)", "Otorgar becas, comedor y atención médica", "Consentimiento expreso por escrito", "Ninguno", "No", "3 años después del egreso" if c.f >= "2020-03-20" else "—"),
             ("RAT-04", "Gestión de personal", "Responsable", "Docentes y administrativos", "Identificación, laborales, bancarios, salud ocupacional", "Gestionar la relación laboral y las planillas", "Relación laboral", "Entidades previsionales y tributarias", "No", "30 años (obligación previsional)"),
             ("RAT-05", "Aulas virtuales", "Responsable", "Estudiantes y docentes", "Identificación, correo, actividad en cursos", "Dictar clases virtuales", "Ejercicio de funciones públicas",
              "Proveedor de la plataforma (encargado)" if nube else "Ninguno (plataforma propia en el centro de datos de la OUIS)",
              "Sí: servidores del proveedor en el extranjero" if nube else "No", "Hasta 1 año después del cierre del semestre" if c.f >= "2020-03-20" else "—"),
             ("RAT-06", "Bolsa de trabajo", "Responsable", "Egresados", "Identificación, contacto, CV", "Difundir ofertas laborales y conectar con empleadores", "Consentimiento del egresado", "Empresas empleadoras", "No", plazo06),
             ("RAT-07", "Exámenes del Centro de Idiomas por convenio", "Encargado", "Alumnos de instituciones en convenio", "Identificación y notas", "Calificar exámenes según instrucciones de la institución", "Contrato con la institución (responsable)", "La institución en convenio", "No", "Según instrucciones del responsable (máximo 1 año)")]
    if c.f >= "2022-08-15":
        filas.append(("RAT-08", "Gestión de la investigación", "Responsable", "Investigadores y participantes de investigaciones", "Identificación, contacto, datos del proyecto", "Registrar proyectos y participantes", "Consentimiento de los participantes", "Entidades financiadoras (informes agregados)", "No", "10 años después del cierre del proyecto"))
    return f"""## 1. Propósito

Mantener los registros necesarios para demostrar cómo trata la Universidad los datos personales (control {ctl} de {c.ed}). El registro se conserva en la {c.plataforma} con acceso restringido a la {c.coord_s}.

## 2. Actividades de tratamiento

{tabla(["Código", "Actividad", "Rol UNSA", "Titulares", "Datos", "Finalidad", "Base legal", "Destinatarios", "Transferencia internacional", "Conservación"], filas)}

## 3. Mantenimiento

La {c.coord_s} actualiza el registro cuando se crea o modifica un tratamiento y lo revisa completo una vez al año. Cada actualización genera una nueva versión.
"""


def d10(c, v):
    alerta = c.f >= "2021-02-26"
    resp = c.coord_s if c.f >= "2022-07-01" else "Secretaría General (trámite documentario)"
    canal = ("**Formulario público ARCO-P** de la mesa de partes digital de la plataforma PIMS (no requiere cuenta)." if c.f >= "2022-01-01"
             else "**Formulario ARCO-P** en el portal web institucional.")
    ref = f"los controles {c.ctl('A.1.3.7 y A.1.3.10', 'A.7.3.6 y A.7.3.9')} de {c.ed}" + (f" y el reglamento {c.reg}" if c.f >= "2025-03-30" else "")
    return f"""## 1. Propósito

Definir cómo se atienden las solicitudes de los titulares para ejercer sus derechos de acceso, rectificación, cancelación, oposición y portabilidad (ARCO-P), según {ref}.

## 2. Canales

- {canal}
- **Correo:** {c.mail}.
- **Presencial:** mesa de partes de la Universidad, con el formato F-ARCO-01.

## 3. Requisitos de la solicitud

1. Nombre completo del titular y documento de identidad (o de su representante, con poder).
2. Derecho que desea ejercer y descripción de lo que pide.
3. Datos de contacto para la respuesta.
4. Documentos que sustenten la rectificación, si corresponde.

## 4. Pasos

{tabla(["Paso", "Responsable", "Plazo interno"], [("1. Registrar la solicitud (se genera un código de seguimiento)", resp, "1 día hábil"),
        ("2. Verificar la identidad del solicitante", resp, "2 días hábiles"), ("3. Derivar al dueño del proceso que trata los datos", resp, "1 día hábil"),
        ("4. Atender el derecho (consultar, corregir, suprimir o dejar de tratar los datos)", "Dueño del proceso", "5 días hábiles"),
        ("5. Responder al titular por el canal que eligió", resp, "1 día hábil"), ("6. Cerrar la solicitud y registrar la fecha de respuesta", resp, "—")])}

**Plazo interno total:** 10 días hábiles. Si el caso es complejo, se informa al titular el motivo y la nueva fecha antes de que venza el plazo.{" El registro alerta al responsable cuando faltan 3 días hábiles para el vencimiento (atiende HAL-2020-003)." if alerta else ""}

## 5. Atención por tipo de derecho

- **Acceso:** se informa al titular qué datos suyos trata la Universidad, con qué finalidad y a quién se comunicaron.
- **Rectificación:** se corrigen los datos inexactos o incompletos con el sustento presentado.
- **Cancelación:** se suprimen los datos que ya no son necesarios, salvo los que la ley obliga a conservar (p. ej., el historial académico); en ese caso se explica el motivo.
- **Oposición:** se deja de tratar los datos para la finalidad objetada, salvo obligación legal.
- **Portabilidad:** a pedido del titular, la Universidad transmite su historial académico directamente a la institución educativa que él indique.

## 6. Comunicación a terceros

Si los datos rectificados o suprimidos se comunicaron a terceros, se les informa el cambio por escrito.

## 7. Registros

Cada solicitud queda registrada con su código, fechas, responsable y respuesta. El indicador de cumplimiento de plazo alimenta el objetivo OBJ-1 (SIM-PIMS-06).
"""


def d11(c, v):
    roles = "2023-04-28" <= c.f and not c.nueva  # HAL-2022-E01 corregido en 2.1; S-10 lo pierde en 3.1
    ref = f"controles {c.ctl('A.3.11 y A.3.12', '6.13.1.4 y 6.13.1.5')} de {c.ed}" + ("" if c.nueva else f" ({c.i27001})")
    if roles:
        atencion = tabla(["Etapa", "Responsable", "Plazo según severidad"], [
            ("1. Registro y clasificación", "Mesa de ayuda de la OTI", "Inmediato"),
            ("2. Contención", "Jefe de la Unidad de Infraestructura Tecnológica y Soporte Técnico", "Crítica 4 h · alta 24 h · media 72 h · baja 5 días hábiles"),
            ("3. Erradicación y recuperación", "Jefe de la Unidad de Infraestructura Tecnológica y Soporte Técnico", "Según el plan de recuperación"),
            ("4. Evaluación de datos personales afectados", c.coord, "24 h desde la contención"),
            ("5. Lecciones aprendidas", "Jefe de la OTI", "10 días hábiles desde el cierre")])
    else:
        atencion = """1. **Registro:** se registra el incidente con fecha, descripción, sistemas y datos afectados.
2. **Clasificación:** se clasifica la severidad (baja, media, alta, crítica) según el número de titulares afectados y el tipo de datos.
3. **Contención:** se aíslan los equipos o se bloquean las cuentas comprometidas.
4. **Erradicación y recuperación:** se eliminan las causas y se restablecen los servicios desde copias de seguridad.
5. **Lecciones aprendidas:** se documentan las causas y las mejoras para evitar que se repita.

Los incidentes se atienden según su severidad y la disponibilidad del personal técnico."""
    incs = [i for i in D.INCIDENTES if i[0][4:8] == str(c.y)]
    sev = {k: sum(1 for i in incs if i[3] == k) for k in "LMH"}
    registro = (f"En {c.y} se registraron {len(incs)} incidentes (simulados) hasta la fecha de esta versión: {sev['L']} de severidad baja, {sev['M']} media y {sev['H']} alta."
                if not c.nueva else "En 2026 se registraron 7 incidentes (simulados): 4 de severidad baja, 2 media y 1 alta (suplantación de una cuenta del personal de Servicios Académicos, que derivó en el riesgo R-01).")
    elab = "Elaborado por la " + c.ti
    return f"""## 1. Propósito

Establecer cómo se reportan, evalúan y atienden los incidentes que afectan la seguridad de la información o los datos personales ({ref}). {elab}.

## 2. Qué es un incidente

Cualquier evento que comprometa la confidencialidad, integridad o disponibilidad de la información, por ejemplo: acceso no autorizado a una cuenta, envío de datos personales al destinatario equivocado, pérdida de un equipo o de documentos con datos personales, infección por software malicioso.

## 3. Reporte

Cualquier trabajador o estudiante que detecte un incidente lo reporta de inmediato:

- {"en el módulo Incidentes de la plataforma PIMS, o" if c.f >= "2022-01-01" else "en el formulario de la mesa de ayuda, o"}
- al correo incidentes@unsa-simulada.example, o
- por teléfono a la mesa de ayuda de la {c.ti_s} (anexo simulado 3100).

## 4. Atención

{atencion}

## 5. Datos personales afectados

Si el incidente afecta datos personales, se evalúa si corresponde informar a los titulares afectados y a la autoridad nacional de protección de datos.

## 6. Registros

Todos los incidentes y sus acciones se conservan en {"el módulo Incidentes de la plataforma PIMS" if c.f >= "2022-01-01" else "el registro de incidentes de la OUIS"}. {registro}
"""


def d12(c, v):
    y = c.y
    if c.nueva:
        previos = "; ".join(f"{h['hal']} ({h['clas']})" for a in audits_del_anio(2025) for h in a["hallazgos"])
        prioridad = "los procesos con riesgos extremos o altos (Servicios Académicos, Bienestar, Seguimiento de egresados) se auditan primero y con mayor profundidad."
        tabla_aud = tabla(["Código", "Tipo", "Objetivo", "Criterios", "Alcance", "Fechas", "Auditor líder", "Equipo auditor"], [
            ("AUD-2026-001", "Interna", "Verificar la conformidad del PIMS con ISO/IEC 27701:2025 antes de la revisión por la dirección", "Cláusulas 4 a 10 y controles aplicables del Anexo A de ISO/IEC 27701:2025; política SIM-PIMS-02; Ley N.° 29733", "Procesos del alcance SIM-PIMS-01", "2026-11-09 al 2026-11-20", "Ing. Rosa Ficticia Mamani, Jefa de la OPDP", "Analista de la OPDP; un especialista de la OTI")])
        resultados = f"**Resultados previos:** se verificarán los hallazgos de 2025 de la auditoría interna y de la recertificación: {previos}."
        elabora, aprueba_m = "la OPDP", "CPSI"
    else:
        auds = audits_del_anio(y)
        prev = [h for a in audits_del_anio(y - 1) for h in a["hallazgos"]]
        prioridad = ("todos los procesos del alcance se auditan con la misma profundidad." if c.f < "2020-05-15"
                     else "los procesos con riesgos altos del periodo, con incidentes o con hallazgos abiertos se auditan primero y con mayor profundidad (criterios de priorización por riesgo).")
        filas = []
        for a in auds:
            if a["tipo"] == "I":
                filas.append((a["codigo"], "Interna", a["objetivo"], a["criterios"].split(";")[0], a["alcance"].split(";")[0], f"{a['inicio']} al {a['fin']}",
                              persona(a["lider"], a["inicio"]), "; ".join(persona(u, a["inicio"]) for u in a["equipo"])))
            else:
                filas.append((a["codigo"], "Externa (organismo de certificación)", a["objetivo"], a["criterios"].split(";")[0], "Todo el alcance", f"{a['inicio']} al {a['fin']}", "Organismo de certificación (simulado)", "—"))
        tabla_aud = tabla(["Código", "Tipo", "Objetivo", "Criterios", "Alcance", "Fechas", "Auditor líder", "Equipo auditor"], filas)
        resultados = ("**Resultados previos:** primer año del PIMS; no hay auditorías anteriores." if y == 2019
                      else "**Resultados previos:** se verificarán los hallazgos de " + str(y - 1) + ": " + "; ".join(f"{h['hal']} ({h['clas']})" for h in prev) + ".")
        elabora, aprueba_m = f"la {c.cal}", c.com_s
    return f"""## 1. Propósito

Planificar las auditorías del PIMS de {y} para verificar si el sistema cumple los requisitos de {c.ed} y los propios de la Universidad, y si está implementado y se mantiene eficazmente ({c.cl("9.2")}). Elabora {elabora}.

## 2. Frecuencia y criterios del programa

- **Frecuencia:** una auditoría interna completa al año; auditorías adicionales tras incidentes de severidad alta o cambios importantes.{" Auditoría externa del ciclo trienal en " + str(y) + "." if y in (2019, 2022, 2025) else ""}
- **Prioridad:** {prioridad}
- {resultados}

## 3. Auditorías programadas

{tabla_aud}

## 4. Métodos

- Revisión documental de la información documentada del PIMS{" en la plataforma PIMS" if y >= 2022 else ""}.
- Entrevistas con los dueños de proceso{" (de forma remota por la emergencia sanitaria)" if y == 2020 else ""}.
- Muestreo de registros: solicitudes ARCO-P, incidentes, capacitaciones y consentimientos.{chr(10) + "- Apoyo del agente de IA de evidencias y auditoría para preparar la lista de verificación y proponer hallazgos, **siempre revisados por el equipo auditor**." if c.nueva else ""}

## 5. Responsabilidades

- **{aprueba_m}:** aprueba el programa y recibe el informe.
- **Auditor líder:** planifica cada auditoría, dirige al equipo y elabora el informe.
- **Dueños de proceso:** facilitan las evidencias y elaboran los planes de acción de los hallazgos.

## 6. Planificación de cada auditoría

El auditor líder elabora un plan con objetivos, alcance, criterios, agenda, auditados y lista de verificación, y lo comunica a los auditados con al menos 5 días hábiles de anticipación.

## 7. Informe y seguimiento

- El informe de auditoría se presenta al {aprueba_m} y a los dueños de proceso dentro de los 10 días hábiles siguientes al cierre.
- Los hallazgos se registran {"en el módulo Auditorías de la plataforma PIMS" if y >= 2022 else "en el registro de no conformidades (SIM-PIMS-14)"} como no conformidad, observación u oportunidad de mejora, con sus planes de acción.
- La {c.coord_s if c.nueva else c.cal} hace seguimiento mensual del avance de los planes de acción, y cada auditoría verifica la eficacia de las acciones de la anterior (ISO 19011, 6.7).
"""


def d13(c, v):
    y = c.y
    if c.nueva:
        return D13_V31
    auds = [a for a in audits_del_anio(y) if a["fin"] <= c.f]
    res = "; ".join(f"{a['codigo']}: {sum(h['clas'] == 'N' for h in a['hallazgos'])} N, {sum(h['clas'] == 'O' for h in a['hallazgos'])} O, {sum(h['clas'] == 'M' for h in a['hallazgos'])} M" for a in auds)
    r = OBJ_VAL[y]
    cambios = {2019: "- Publicación de ISO/IEC 27701:2019 (2019-08) y extensión del SGSI al PIMS.",
               2020: "- Sin cambios relevantes en el marco legal.",
               2021: "- Continúa el trabajo remoto parcial y el uso de plataformas en la nube (aulas virtuales).\n- Reorganización institucional en preparación (ROF 2022).",
               2022: "- Aprobación del organigrama ROF 2022: la OUIS pasa a ser la OTI.\n- Encargo de la función de oficial de datos personales (2022-07).\n- Publicación de ISO/IEC 27001:2022 (2022-10).",
               2023: "- Transición de la declaración de aplicabilidad a ISO/IEC 27001:2022.",
               2024: "- Migración del correo institucional a la nube (2024-03).\n- Publicación del nuevo reglamento de la Ley N.° 29733, D.S. N.° 016-2024-JUS (2024-11-30).",
               2025: "- Entrada en vigencia del D.S. N.° 016-2024-JUS (2025-03-30) y creación de la OPDP (2025-04).\n- Cambio de proveedor de aulas virtuales (2025-02).\n- Publicación de ISO/IEC 27701:2025 (2025-10)."}[y]
    partes = "" if y == 2020 else f"""
**3.3 Cambios en las necesidades y expectativas de las partes interesadas.**
- Titulares: {"mayor uso de canales digitales para ejercer sus derechos" if y >= 2021 else "solicitudes de información sobre el uso de sus datos en la admisión"}.
- Autoridad nacional de protección de datos: {"nuevas obligaciones del reglamento vigente" if y >= 2024 else "sin cambios"}.
- Instituciones en convenio del Centro de Idiomas: sin cambios en sus instrucciones.
"""
    acuerdos = tabla(["N.°", "Acuerdo", "Responsable", "Plazo"], [
        (f"AC-{y}-01", "Aprobar los planes de acción de los hallazgos de auditoría del año", c.coord, f"{y + 1}-01-31"),
        (f"AC-{y}-02", "Mantener el presupuesto del PIMS para el año siguiente", "Director General de Administración", f"{y + 1}-03-31"),
        (f"AC-{y}-03", "Revisar el alcance del PIMS con los cambios del periodo", c.coord, f"{y + 1}-03-31")])
    return f"""## 1. Asistentes

Rector(a) (preside), Vicerrector Académico, Vicerrectora de Investigación, Director General de Administración, {c.coord}, {c.jti}, {c.jaj}, Jefa de la {c.cal}.

## 2. Propósito

Revisar el PIMS para asegurar que sigue siendo conveniente, adecuado y eficaz, según {c.cl("9.3")}.

## 3. Temas revisados

**3.1 Acciones de revisiones anteriores.** {"No aplica: es la primera revisión por la dirección del PIMS." if y == 2019 else f"Los acuerdos AC-{y - 1}-01 a AC-{y - 1}-03 se cumplieron."}

**3.2 Cambios en las cuestiones externas e internas.**
{cambios}
{partes}
**3.4 Desempeño del PIMS.**
- Objetivos {y} (SIM-PIMS-06): OBJ-1 {r[0]} %, OBJ-2 {r[1]} %, OBJ-3 {r[2]} %, OBJ-4 {r[3]} riesgos extremos.
- Resultados de auditoría: {res or "la auditoría del año aún no concluye"}.
- No conformidades y acciones correctivas: ver SIM-PIMS-14 (corte {y}).

## 4. Acuerdos

{acuerdos}

## 5. Conclusión

La dirección considera que el PIMS es conveniente y adecuado; su eficacia se evaluará con el cierre de los planes de acción.
"""


D13_V31 = """## 1. Asistentes

Rectora (preside), Vicerrector Académico, Director General de Administración, Jefa de la OPDP, Jefe de la OTI, Jefa de la Oficina de Asesoría Jurídica.

## 2. Propósito

Revisar el PIMS para asegurar que sigue siendo conveniente, adecuado y eficaz, según la cláusula 9.3 de ISO/IEC 27701:2025. Es la primera revisión por la dirección de 2026; la anterior se realizó el 2025-12-15 y la siguiente se realizará en diciembre de 2026, después de la auditoría interna AUD-2026-001.

## 3. Temas revisados

**3.1 Acciones de revisiones anteriores.** Los acuerdos AC-2025-01 a AC-2025-03 de la revisión del 2025-12-15 se cumplieron.

**3.2 Cambios en las cuestiones externas e internas.**
- Se publicó un proyecto de modificación del reglamento de la Ley N.° 29733 (simulado), que podría ampliar las obligaciones de notificación de incidentes.
- Los documentos del PIMS se adecuaron a ISO/IEC 27701:2025 (versiones 3.1).

**3.3 Desempeño del PIMS.**
- Objetivos 2026 (SIM-PIMS-06): OBJ-1 en meta (96 %); OBJ-2, OBJ-3 y OBJ-4 en riesgo.
- No conformidades y acciones correctivas: 3 no conformidades de 2026 por incidentes y revisiones (registro SIM-PIMS-14).
- Seguimiento y medición: el Dashboard Ejecutivo de la plataforma PIMS muestra un índice general de 58 %.
- Resultados de auditoría: AUD-2025-001 (1 N, 1 O, 1 M) y la recertificación AUD-2025-002 (2 O); la auditoría interna de 2026 está programada para noviembre (SIM-PIMS-12).

**3.4 Oportunidades de mejora.**
- Automatizar la verificación de contratos con encargados.
- Usar el agente de IA de evidencias y auditoría para preparar la auditoría interna.

## 4. Acuerdos

| N.° | Acuerdo | Responsable | Plazo |
|---|---|---|---|
| AC-01 | Asignar S/ 15 000 adicionales para acelerar el plan de capacitación (OBJ-2) | Director General de Administración | 2026-08-31 |
| AC-02 | Priorizar la firma de adendas con los proveedores de la nube (OBJ-3, riesgo R-03) | Jefa de la Oficina de Asesoría Jurídica | 2026-09-30 |
| AC-03 | Evaluar el impacto del proyecto de modificación del reglamento y proponer cambios al procedimiento de incidentes | Jefa de la OPDP | 2026-10-31 |
| AC-04 | Mantener sin cambios el alcance del PIMS para 2026 | — | — |

## 5. Conclusión

La dirección considera que el PIMS es conveniente y adecuado, pero su eficacia aún es parcial por el avance de los objetivos OBJ-2 a OBJ-4.
"""


def d14(c, v):
    corte = c.f
    filas = []
    for codigo, (a, h) in HALS.items():
        if h["clas"] == "M" or a["fin"] > corte or int(a["codigo"][4:8]) < c.y - 1:
            continue
        x = h["acciones"][0]
        estado = f"Cerrada ({x['cierre']})" if x["cierre"] and x["cierre"] <= corte else f"En progreso (plazo {x['plazo']})"
        ver = [f"{vi['evidencia'].split(']')[0]}] {va['codigo']}" for va, vi in VERIF.get(codigo, []) if va["fin"] <= corte]
        verif = ver[-1] if ver else ("Pendiente (AUD-2026-001)" if c.nueva else "Pendiente (próxima auditoría)")
        filas.append((codigo, a["fin"], f"Auditoría {a['codigo']}", h["texto"], x["texto"], x["responsable"], x["plazo"], estado, verif))
    if not c.nueva:
        return f"""## 1. Propósito

Registrar las no conformidades y observaciones del PIMS, sus acciones correctivas y la verificación de su eficacia, según {c.cl("10.2")}.

## 2. Registro (corte al {corte})

{tabla(["Código", "Fecha", "Origen", "No conformidad u observación", "Acción correctiva", "Responsable", "Fecha compromiso", "Estado", "Verificación de eficacia"], filas)}

## 3. Análisis de tendencia

Hallazgos recurrentes del periodo: {"responsabilidad de la protección de datos sin asignar" if c.y <= 2021 else ("contratos con encargados y recursos de la función de protección de datos" if c.y <= 2024 else "contratos con encargados y adecuación al nuevo reglamento")}. Se informó en la revisión por la dirección (SIM-PIMS-13).
"""
    return D14_V31.replace("{{FILAS_HAL}}", "\n".join("| " + " | ".join(str(x) for x in f) + " |" for f in filas))


D14_V31 = """## 1. Propósito

Registrar las no conformidades del PIMS, sus causas, las acciones correctivas y sus resultados, según la cláusula 10.2 de ISO/IEC 27701:2025.

## 2. Registro de no conformidades de 2026

| Código | Fecha | Origen | No conformidad | Corrección inmediata | Causa raíz | ¿Puede repetirse en otras áreas? | Acción correctiva | Responsable | Fecha compromiso | Estado | Verificación de eficacia |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NC-2026-01 | 2026-04-14 | Incidente INC-2026-002 (suplantación de cuenta en Servicios Académicos) | Cuentas del personal sin doble factor de autenticación | Se bloqueó la cuenta y se cambiaron las contraseñas | No existía un requisito institucional de doble factor | Sí: todas las áreas con acceso al sistema académico | Implementar doble factor en el sistema académico (riesgo R-01) | Jefe de la OTI | 2026-09-30 | Cerrada (2026-09-28) | — |
| NC-2026-02 | 2026-05-22 | Incidente INC-2026-003 (lista de notas enviada a un correo externo equivocado) | Envío de datos personales por correo sin cifrar | Se pidió al destinatario eliminar el correo; confirmó por escrito | Falta de una regla para enviar datos personales | Sí: todas las facultades | Publicar una regla de envío seguro y habilitar carpetas compartidas cifradas (riesgo R-05) | Jefe de la OTI | 2026-10-31 | Cerrada (2026-10-10) | — |
| NC-2026-03 | 2026-06-30 | Revisión de la OPDP | Fichas socioeconómicas en papel en un armario sin llave en Bienestar | Se trasladaron a un archivador con llave | Ausencia de lineamientos para documentos físicos con datos sensibles | Sí: Admisión y Recursos Humanos | Digitalizar las fichas y eliminar el papel con acta (riesgo R-02) | Jefa de la Unidad de Salud y Psicopedagogía | 2026-12-15 | Abierta (40 %) | — |

## 3. Hallazgos de auditoría en seguimiento

| Código | Fecha | Origen | Hallazgo | Acción correctiva | Responsable | Fecha compromiso | Estado | Verificación de eficacia |
|---|---|---|---|---|---|---|---|---|
{{FILAS_HAL}}

## 4. Análisis de tendencia

Las tres no conformidades de 2026 tienen una causa común: la falta de reglas institucionales para proteger datos personales en el trabajo diario. Se informó al CPSI en la revisión por la dirección del 2026-07-28 (SIM-PIMS-13).

## 5. Cambios al PIMS

A partir de NC-2026-02, se agregó el riesgo R-05 al plan de tratamiento (SIM-PIMS-05).
"""

GEN = {"SIM-PIMS-01": d01, "SIM-PIMS-02": d02, "SIM-PIMS-03": d03, "SIM-PIMS-04": d04, "SIM-PIMS-05": d05, "SIM-PIMS-06": d06,
       "SIM-PIMS-07": d07, "SIM-PIMS-08": d08, "SIM-PIMS-09": d09, "SIM-PIMS-10": d10, "SIM-PIMS-11": d11, "SIM-PIMS-12": d12,
       "SIM-PIMS-13": d13, "SIM-PIMS-14": d14}


# ------------------------------------------------------------------------------------------------ encabezado e historial
def encabezado(d, v, f, c):
    cod = d["codigo"]
    cat = d["categoria"]
    if cat in ("PO", "RS"):
        aprob = f"Consejo Universitario — {num('Acuerdo', c)}-CU" if cat == "PO" else f"Rectorado — {num('Resolución Rectoral', c)}-R"
    elif cat in ("PR", "PL"):
        aprob = f"{c.com} — {num('Acta', c)}-{c.com_s}"
    else:
        aprob = c.coord
    elab = {"SIM-PIMS-07": f"{c.rrhh} y {c.coord_s}", "SIM-PIMS-11": c.ti, "SIM-PIMS-12": "OPDP" if c.nueva else c.cal}.get(cod, c.coord_u)
    filas = [("Código", cod), ("Versión", corta(v)), ("Fecha de aprobación", f), ("Elaborado por", elab), ("Aprobado por", aprob), ("Clasificación", "Pública" if cod == "SIM-PIMS-02" else "Uso interno")]
    if cod == "SIM-PIMS-05" and c.nueva:  # S-04
        filas = [("Código", cod), ("Versión", "3.1"), ("Fecha", f), ("Elaborado por", "Oficina de Protección de Datos Personales (OPDP)"),
                 ("Estado", "Presentado al CPSI; **pendiente de aprobación**"), ("Clasificación", "Uso interno")]
    if cod == "SIM-PIMS-08" and c.nueva:  # S-07
        filas = [("Código", cod), ("Versión", "3.1 (borrador)"), ("Fecha", f), ("Elaborado por", "Oficina de Protección de Datos Personales (OPDP)"),
                 ("Revisado por", "—"), ("Aprobado por", "— (pendiente de firma)"), ("Estado", "Borrador — **en uso desde marzo de 2026**"), ("Clasificación", "Uso interno")]
    if cod == "SIM-PIMS-13":
        filas = [("Código", cod), ("Versión", corta(v)), ("Fecha de la sesión", f), ("Lugar", "Sala de sesiones del Rectorado (simulada)"),
                 ("Elaborado por", f"Secretaría del {c.com_s}"), ("Aprobado por", "Rector(a) (firma simulada)"), ("Clasificación", "Uso interno")]
    if cod == "SIM-PIMS-14":
        filas = [("Código", cod), ("Versión", f"{corta(v)} — corte al {f}"), ("Responsable", c.coord_u), ("Clasificación", "Uso interno")]
    return tabla(["Campo", "Valor"], filas)


def historial(d, v):
    vs = [x for x in d["versiones"] if float(x[0]) <= float(v)]
    return "\n## Historial de cambios\n\n" + tabla(["Versión", "Fecha", "Cambio"], [(corta(a), b, s) for a, b, s in vs]) + "\n"


def nombre(d, v, f):
    return f"{d['codigo']}_{d['slug']}_v{corta(v)}_{f[:4]}.md"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    HIST.mkdir(parents=True, exist_ok=True)
    escritos = []
    for d in D.DOCUMENTOS:
        ultima = d["versiones"][-1][0]
        for v, f, _ in d["versiones"]:
            c = C(f, v)
            titulo = TITULOS[d["codigo"]].format(anio=c.y)
            cuerpo = GEN[d["codigo"]](c, v)
            texto = f"# {titulo}\n\n{ROTULO}\n\n{encabezado(d, v, f, c)}\n\n{cuerpo.rstrip()}\n"
            if f >= "2020-07-10":
                texto += historial(d, v)
            destino = (DOCS if v == ultima else HIST) / nombre(d, v, f)
            destino.write_text(texto, encoding="utf-8", newline="\n")
            escritos.append(destino)
    # Índice: versión vigente de cada documento al inicio de cada auditoría interna
    internas = [a for a in D.AUDITORIAS if a["tipo"] == "I"]
    filas = []
    for d in D.DOCUMENTOS:
        fila = [d["codigo"]]
        for a in internas:
            vig = [x for x in d["versiones"] if x[1] <= a["inicio"]]
            fila.append(corta(vig[-1][0]) if vig else "—")
        filas.append(fila)
    indice = ("# Versiones vigentes de los documentos SIM-PIMS al inicio de cada auditoría interna\n\n" + ROTULO + "\n\n"
              "Sirve para auditar un año pasado con los documentos que estaban vigentes. Generado por `simulacion/generar_documentos_SIM-PIMS_2019-2026.py`.\n\n"
              + tabla(["Documento"] + [a["codigo"] for a in internas], filas) + "\n")
    (HIST / "INDICE_versiones_vigentes_por_anio.md").write_text(indice, encoding="utf-8", newline="\n")
    print(f"{len(escritos)} documentos: {sum(1 for p in escritos if p.parent == DOCS)} vigentes en documentos/, "
          f"{sum(1 for p in escritos if p.parent == HIST)} en documentos/historico/ + índice")


if __name__ == "__main__":
    main()
