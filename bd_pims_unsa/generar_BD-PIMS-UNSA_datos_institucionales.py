"""Genera los datos institucionales de la BD-PIMS-UNSA (paso C): roles, usuarios sintéticos, perfiles y procesos.

Entrada : bd_pims_unsa/BD-PIMS-UNSA_semilla_unidades_por_periodo.csv
          bd_pims_unsa/BD-PIMS-UNSA_semilla_usuarios_cargos_CAP.csv
          bd_pims_unsa/BD-PIMS-UNSA_semilla_procesos.csv
Salida  : bd_pims_unsa/BD-PIMS-UNSA_datos_institucionales_PostgreSQL.sql

Se carga DESPUÉS de BD-PIMS-UNSA_esquema_y_semillas_PostgreSQL.sql. Solo genera un archivo: no escribe en ninguna base.
Reglas:
  * Contraseña «!» = contraseña inutilizable de Django: ningún usuario sintético puede iniciar sesión.
  * Correos @unsa-simulada.example; nombres con «Ficticio/a» o «Simulado/a» (convención C7).
  * auth_user_groups y core_userprofile guardan el estado VIGENTE (2026-12); la historia de cargos 2019–2026
    está en el CSV y en BD-PIMS-UNSA_Modelo_institucional_y_CAP_sintetico.md.

Uso: python bd_pims_unsa/generar_BD-PIMS-UNSA_datos_institucionales.py
"""
import csv
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SALIDA = AQUI / "BD-PIMS-UNSA_datos_institucionales_PostgreSQL.sql"
CORREO = "unsa-simulada.example"
EXTERNO = "Organismo de certificación (simulado)"

ROLES = [  # id, nombre, descripción, permisos
    (1, "Administrador", "Coordina el PIMS en la plataforma: gestiona usuarios, roles y todos los módulos. Lo ejerce la OPDP desde 2025-04.", "todo"),
    (2, "Auditor", "Equipo auditor del PIMS (Oficina de Gestión de la Calidad y auditores externos): consulta todos los módulos y registra auditorías, listas de verificación, hallazgos y planes de acción.", "auditor"),
    (3, "Editor", "Dueños de proceso y unidades técnicas: consultan todo y mantienen los registros de su proceso (documentos, activos, tratamientos, incidentes, consentimientos, ARCO-P y planes de acción).", "editor"),
    (4, "Lector", "Alta dirección, asesoría legal y planeamiento: solo consulta.", "lector"),
]
TABLAS_AUDITOR = ["audit", "auditchecklistitem", "auditfinding", "auditactionplan"]
TABLAS_EDITOR = ["document", "documentversion", "process", "asset", "risktreatment", "risktreatmentactivity",
                 "auditactionplan", "incident", "incidentaction", "consent", "arcorequest"]


def q(v) -> str:
    return "NULL" if v is None else "'" + str(v).replace("'", "''") + "'"


def leer(nombre):
    with (AQUI / nombre).open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def permisos_sql(gid: int, tipo: str) -> str:
    base = (f"INSERT INTO pims_unsa.auth_group_permissions (group_id, permission_id)\n"
            f"SELECT {gid}, p.id FROM pims_unsa.auth_permission p\n"
            f"JOIN pims_unsa.django_content_type c ON c.id = p.content_type_id\nWHERE c.app_label = 'core'")
    if tipo == "todo":
        return base + ";"
    if tipo == "lector":
        return base + " AND p.codename LIKE 'view\\_%';"
    tablas = TABLAS_AUDITOR if tipo == "auditor" else TABLAS_EDITOR
    escritura = ", ".join(q(f"{a}_{t}") for t in tablas for a in ("add", "change"))
    return base + f" AND (p.codename LIKE 'view\\_%' OR p.codename IN ({escritura}));"


def main() -> None:
    unidades = {u["codigo"]: u for u in leer("BD-PIMS-UNSA_semilla_unidades_por_periodo.csv")}
    usuarios = leer("BD-PIMS-UNSA_semilla_usuarios_cargos_CAP.csv")
    procesos = leer("BD-PIMS-UNSA_semilla_procesos.csv")
    rol_id = {r[1]: r[0] for r in ROLES}

    out = ["-- =============================================================================",
           "-- BD-PIMS-UNSA — Datos institucionales (paso C): roles, usuarios sintéticos, perfiles y procesos.",
           "-- DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA. Personas, cargos y fechas son ficticios.",
           "-- Generado por generar_BD-PIMS-UNSA_datos_institucionales.py. No editar a mano.",
           "-- Cargar después de BD-PIMS-UNSA_esquema_y_semillas_PostgreSQL.sql.",
           "-- =============================================================================",
           "\\set ON_ERROR_STOP on", "BEGIN;", "", "-- Roles (auth_group + core_roleprofile)"]
    for gid, nombre, desc, tipo in ROLES:
        out.append(f"INSERT INTO pims_unsa.auth_group (id, name) VALUES ({gid}, {q(nombre)});")
        out.append(f"INSERT INTO pims_unsa.core_roleprofile (id, description, is_system, group_id) VALUES ({gid}, {q(desc)}, true, {gid});")
        out.append(permisos_sql(gid, tipo))

    out += ["", "-- Usuarios sintéticos (contraseña inutilizable «!»), rol vigente y perfil"]
    for u in usuarios:
        uid, hasta = int(u["id"]), u["hasta"] or None
        cargo = u["cargo_desde_2022"] if u["cargo_desde_2022"] != "—" and (not hasta or hasta >= "2022") else u["cargo_2019_2021"]
        if u["unidad"] == "EXT":
            area = EXTERNO
        else:
            und = unidades[u["unidad"]]
            area = und["nombre_2019_2021"] if hasta and hasta < "2022" else und["nombre_desde_2022"]
        out.append("INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, "
                   "email, is_staff, is_active, date_joined) VALUES "
                   f"({uid}, '!', NULL, false, {q(u['username'])}, {q(u['nombres'])}, {q(u['apellidos'])}, "
                   f"{q(u['username'] + '@' + CORREO)}, false, {'false' if hasta else 'true'}, {q(u['desde'] + ' 08:00:00-05')});")
        out.append(f"INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES ({uid}, {rol_id[u['rol_sistema']]});")
        out.append("INSERT INTO pims_unsa.core_userprofile (id, area, \"position\", user_id, is_platform_admin, must_change_password) "
                   f"VALUES ({uid}, {q(area[:100])}, {q(cargo[:100])}, {uid}, false, false);")

    out += ["", "-- Procesos del alcance del PIMS (nombres de unidad del organigrama 2022)"]
    for n, p in enumerate(procesos, start=1):
        ts = q(p["creado_en"] + " 09:00:00-05")
        out.append("INSERT INTO pims_unsa.core_process (id, created_at, updated_at, is_deleted, deleted_at, code, name, type, area, "
                   "responsible, objective, status, created_by_id, deleted_by_id, updated_by_id) VALUES "
                   f"({n}, {ts}, {ts}, false, NULL, {q(p['codigo'])}, {q(p['nombre'])}, {q(p['tipo'])}, "
                   f"{q(unidades[p['unidad']]['nombre_desde_2022'][:100])}, {q(p['responsable_cargo'][:100])}, {q(p['objetivo'])}, "
                   f"'A', {int(p['creado_por_id'])}, NULL, NULL);")

    out += ["", "-- Secuencias"]
    for tabla in ("auth_group", "core_roleprofile", "auth_user", "auth_user_groups", "core_userprofile",
                  "auth_group_permissions", "core_process"):
        out.append(f"SELECT setval(pg_get_serial_sequence('pims_unsa.{tabla}', 'id'), (SELECT max(id) FROM pims_unsa.{tabla}));")
    out += ["COMMIT;", ""]
    SALIDA.write_text("\n".join(out), encoding="utf-8", newline="\n")
    print(f"{SALIDA.name}: {len(ROLES)} roles, {len(usuarios)} usuarios, {len(procesos)} procesos")


if __name__ == "__main__":
    main()
