"""Genera la base de datos del PIMS de la UNSA (BD-PIMS-UNSA) a partir del volcado de referencia de GESTITEL.

Entrada : InformeInformacion/GESTITEL_Referencia_BD_PIMS/GESTITEL_BD_referencia_esquema_y_semillas_PostgreSQL.sql
          bd_pims_unsa/BD-PIMS-UNSA_semilla_core_gaprequirement_requisitos_P.csv
Salida  : bd_pims_unsa/BD-PIMS-UNSA_esquema_y_semillas_PostgreSQL.sql

Qué adapta (el resto del esquema queda igual, para mantener la referencia que pide el docente):
  1. Esquema de empresa «demo» -> «pims_unsa»; la empresa pasa a ser la UNSA (simulación académica).
  2. Matriz de brecha: los 69 requisitos se redactan para el sistema integrado SGSI/PIMS y se agregan
     los 17 requisitos propios de ISO/IEC 27701:2025 (códigos P-…).
  3. Catálogo de categorías de documento: se agregan las propias de una universidad.
  4. Periodo de evaluación de riesgos inicial -> «Periodo de evaluación 2026».
No agrega usuarios ni datos de negocio: eso lo hace el script de carga de la simulación (paso D).

Uso: python bd_pims_unsa/generar_BD-PIMS-UNSA_desde_referencia.py
"""
import csv
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PROYECTO = AQUI.parents[2]
ENTRADA = PROYECTO / "InformeInformacion" / "GESTITEL_Referencia_BD_PIMS" / "GESTITEL_BD_referencia_esquema_y_semillas_PostgreSQL.sql"
SEMILLA_P = AQUI / "BD-PIMS-UNSA_semilla_core_gaprequirement_requisitos_P.csv"
SALIDA = AQUI / "BD-PIMS-UNSA_esquema_y_semillas_PostgreSQL.sql"
SELLO = "2026-12-02 00:00:00-05"  # fecha de adaptación, usada en created_at / updated_at de las filas nuevas

CABECERA = """-- =============================================================================
-- BD-PIMS-UNSA — Base de datos del PIMS de la Universidad Nacional de San Agustín
-- de Arequipa. DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA (Auditoría de Sistemas 2026-B).
--
-- Origen: volcado de referencia de GESTITEL (migraciones core/0048 + customer/0006),
-- adaptado por generar_BD-PIMS-UNSA_desde_referencia.py el 2026-12-02.
--
-- Contenido:
--   * Esquema "public": tablas de la plataforma (instituciones, dominios, licencias,
--     bitácora de plataforma, configuración del asistente) y tablas de Django.
--   * Esquema "pims_unsa": la UNSA, con la norma integrada ISO/IEC 27001:2022 +
--     ISO/IEC 27701:2025 y los datos semilla adaptados (Anexo A, matriz de brecha
--     SGSI/PIMS con 86 requisitos, catálogos, matrices, metas del tablero).
--   * SIN usuarios, SIN contraseñas, SIN claves de API, SIN datos personales.
--     Los datos sintéticos 2019–2026 se cargan aparte (paso D).
--
-- Uso:
--   createdb -U postgres -E UTF8 bd_pims_unsa
--   psql -U postgres -d bd_pims_unsa -f BD-PIMS-UNSA_esquema_y_semillas_PostgreSQL.sql
-- =============================================================================
"""

# Redacción integrada SGSI/PIMS de los 69 requisitos (solo cambian estas frases).
REDACCION = [
    ("CISO / Responsable de SI designado", "Responsable de seguridad de la información designado (OTI)"),
    ("requerida por ISO 27001.", "requerida por ISO/IEC 27001 e ISO/IEC 27701."),
    ("SGSI", "SGSI/PIMS"),
]

CATEGORIAS_UNSA = [  # código, etiqueta, descripción
    ("RS", "Resolución", "Resolución rectoral o de Consejo Universitario que aprueba o designa"),
    ("AC", "Acta", "Acta de comité, de revisión por la dirección o de reunión de auditoría"),
    ("PL", "Plan o programa", "Plan o programa aprobado (auditoría, capacitación, tratamiento de riesgos)"),
    ("IF", "Informe", "Informe técnico o de auditoría"),
]


def copy_bloque(sql: str, tabla: str):
    m = re.search(rf"^COPY pims_unsa\.{tabla} \((.*?)\) FROM stdin;\n(.*?)^\\\.$", sql, re.S | re.M)
    return m


def main() -> None:
    s = ENTRADA.read_text(encoding="utf-8")

    # 0. Cabecera propia
    s = CABECERA + s[s.index("\\set ON_ERROR_STOP on"):]

    # 1. Institución y dominio (antes del cambio global, por «demo.localhost»)
    s = s.replace("1\tpublic\tGESTITEL\t\\N\t\\N\tt",
                  "1\tpublic\tSistema PIMS-UNSA (plataforma)\t\\N\t\\N\tt")
    s = s.replace("2\tdemo\tEmpresa Demo\t\\N\t\\N\tt",
                  "2\tpims_unsa\tUniversidad Nacional de San Agustín de Arequipa (SIMULACIÓN ACADÉMICA)\t\\N\tpims@unsa-simulada.example\tt")
    s = s.replace("2\tdemo.localhost\tt\t2", "2\tpims-unsa.localhost\tt\t2")
    s = re.sub(r"\bdemo\.", "pims_unsa.", s)
    s = s.replace("CREATE SCHEMA demo;", "CREATE SCHEMA pims_unsa;")
    s = s.replace("Schema: demo;", "Schema: pims_unsa;").replace("Name: demo; Type: SCHEMA", "Name: pims_unsa; Type: SCHEMA")
    assert not re.search(r"\bdemo\b", s.split("\\set ON_ERROR_STOP on", 1)[1]), "quedó una referencia a «demo»"

    # 2. Matriz de brecha
    m = copy_bloque(s, "core_gaprequirement")
    cols = m.group(1).split(", ")
    filas = [r.split("\t") for r in m.group(2).rstrip("\n").split("\n")]
    i_std, i_desc = cols.index("standard"), cols.index("description")
    for f in filas:
        for col in (i_std, i_desc):
            for viejo, nuevo in REDACCION:
                if viejo == "SGSI":
                    f[col] = re.sub(r"\bSGSI\b(?!/)", nuevo, f[col])
                else:
                    f[col] = f[col].replace(viejo, nuevo)
    plantilla = dict(zip(cols, filas[0]))
    nuevas = []
    with SEMILLA_P.open(encoding="utf-8") as fh:
        for n, r in enumerate(csv.DictReader(fh), start=len(filas) + 1):
            d = dict(plantilla)
            d.update({"id": str(n), "created_at": SELLO, "updated_at": SELLO, "soa_clause": r["soa_clause"],
                      "standard": r["standard"], "requirement_code": r["requirement_code"],
                      "description": r["description"], "priority": r["priority"], "status": r["status"]})
            for c in ("current_level", "target_level", "gap", "compliance", "evidence", "improvement_action",
                      "responsible", "due_date", "deleted_at", "created_by_id", "deleted_by_id", "updated_by_id"):
                d[c] = "\\N"
            d["is_deleted"] = "f"
            nuevas.append([d[c] for c in cols])
    total_req = len(filas) + len(nuevas)
    cuerpo = "\n".join("\t".join(f) for f in filas + nuevas) + "\n"
    s = s[:m.start(2)] + cuerpo + s[m.end(2):]
    s = s.replace("setval('pims_unsa.core_gaprequirement_id_seq', 69, true)",
                  f"setval('pims_unsa.core_gaprequirement_id_seq', {total_req}, true)")

    # 3. Categorías de documento
    s = s.replace("Categorías disponibles para clasificar los documentos del SGSI.",
                  "Categorías disponibles para clasificar los documentos del sistema integrado SGSI/PIMS de la UNSA.")
    m = copy_bloque(s, "core_systemcatalogitem")
    filas = m.group(2).rstrip("\n").split("\n")
    ult = max(int(f.split("\t")[0]) for f in filas)
    pos = sum(1 for f in filas if f.split("\t")[10] == "1")
    extra = []
    for k, (cod, etq, desc) in enumerate(CATEGORIAS_UNSA, start=1):
        extra.append("\t".join([str(ult + k), SELLO, SELLO, "f", "\\N", cod, etq, desc, str(pos + k), "t", "1",
                                "\\N", "\\N", "\\N", "\\N", "\\N", "\\N"]))
    s = s[:m.start(2)] + "\n".join(filas + extra) + "\n" + s[m.end(2):]
    s = s.replace(f"setval('pims_unsa.core_systemcatalogitem_id_seq', {ult}, true)",
                  f"setval('pims_unsa.core_systemcatalogitem_id_seq', {ult + len(extra)}, true)")

    # 4. Periodo de evaluación de riesgos
    s = re.sub(r"(\n1\t[^\t]+\t[^\t]+\tf\t\\N\t)Periodo inicial\t2026-10-21\t2027-10-21",
               r"\1Periodo de evaluación 2026\t2026-01-01\t2026-12-31", s, count=1)

    SALIDA.write_text(s, encoding="utf-8", newline="\n")
    print(f"{SALIDA.name}: {total_req} requisitos en la matriz de brecha, {len(extra)} categorías nuevas")


if __name__ == "__main__":
    main()
