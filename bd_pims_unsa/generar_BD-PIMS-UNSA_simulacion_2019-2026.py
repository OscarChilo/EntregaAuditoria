"""Genera los datos sintéticos 2019–2026 de la BD-PIMS-UNSA (paso D) y la clave de evaluación multianual.

Entrada : bd_pims_unsa/simulacion_2019_2026_datos.py (historia) + CSV del paso C + esquema (códigos de la matriz de brecha)
Salida  : bd_pims_unsa/BD-PIMS-UNSA_simulacion_2019-2026_PostgreSQL.sql
          simulacion/clave/clave_historial_2019-2026.md   (NO se envía al modelo)

Orden de carga: esquema → datos institucionales (paso C) → este archivo. Solo genera archivos; no escribe en ninguna base.
Antes de escribir, valida la historia (convenciones C1–C8). Si hay errores, se detiene.

Uso: python bd_pims_unsa/generar_BD-PIMS-UNSA_simulacion_2019-2026.py
"""
import csv
import re
import sys
from datetime import date, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import simulacion_2019_2026_datos as D  # noqa: E402

SALIDA = AQUI / "BD-PIMS-UNSA_simulacion_2019-2026_PostgreSQL.sql"
CLAVE = AQUI.parent / "simulacion" / "clave" / "clave_historial_2019-2026.md"
ESQUEMA = AQUI / "BD-PIMS-UNSA_esquema_y_semillas_PostgreSQL.sql"
CORTE = "2026-11-09"  # inicio de AUD-2026-001: estado de los hallazgos que recibe el agente
HOY = "2026-12-02"
ENTIDAD = "Universidad Nacional de San Agustín de Arequipa (SIMULACIÓN ACADÉMICA)"
EXTERNO = "Organismo de certificación (simulado)"
BANDAS = [("L", 1, 3), ("M", 4, 7), ("H", 8, 11), ("C", 12, 16)]  # matriz 4x4 activa
RANGOS_JSON = '[{"level": "L", "min": 1, "max": 3}, {"level": "M", "min": 4, "max": 7}, {"level": "H", "min": 8, "max": 11}, {"level": "C", "min": 12, "max": 16}]'
RE_HAL = re.compile(r"^HAL-(\d{4})-(\d{3}|E\d{2})$")
RE_CITA = re.compile(r"(SIM-PIMS-\d{2}) v(\d\.\d{2})")
ETIQUETAS = ("[CUMPLE]", "[PARCIAL]", "[NO CUMPLE]", "[SIN EVIDENCIA]", "[NO APLICA]", "[EFICAZ]", "[NO EFICAZ]", "[EN PLAZO]")


# ------------------------------------------------------------------------------------------------ utilidades
def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def ts(d, hora="09:00:00"):
    return None if d is None else f"{d} {hora}-05"


def menos(d, dias):
    return (date.fromisoformat(d) - timedelta(days=dias)).isoformat()


def leer(nombre):
    with (AQUI / nombre).open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


USUARIOS = {int(u["id"]): u for u in leer("BD-PIMS-UNSA_semilla_usuarios_cargos_CAP.csv")}
UNIDADES = {u["codigo"]: u for u in leer("BD-PIMS-UNSA_semilla_unidades_por_periodo.csv")}


def unidad(cod, fecha):
    if cod == "EXT":
        return EXTERNO
    u = UNIDADES[cod]
    return u["nombre_2019_2021"] if fecha < "2022-01-01" else u["nombre_desde_2022"]


def cargo(uid, fecha):
    u = USUARIOS[uid]
    viejo, nuevo = u["cargo_2019_2021"], u["cargo_desde_2022"]
    if fecha < "2022-01-01":
        return viejo if viejo != "—" else nuevo
    return nuevo if nuevo != "—" else viejo


def persona(uid, fecha):
    u = USUARIOS[uid]
    return f"{u['nombres']} {u['apellidos']} ({cargo(uid, fecha)}, {unidad(u['unidad'], fecha)})"


def activo(uid, fecha):
    u = USUARIOS[uid]
    return u["desde"] <= fecha and (not u["hasta"] or fecha <= u["hasta"])


def coordinador(fecha):  # quién coordina el PIMS (paso C, §2)
    return 1 if fecha < "2022-07-01" else (2 if fecha < "2025-04-01" else 3)


def rector(fecha):
    return 11 if fecha < "2021-07-01" else 12


def severidad(p):
    return next(b for b, lo, hi in BANDAS if lo <= p <= hi)


def corta(v):  # 3.10 -> 3.1 (C6)
    may, men = v.split(".")
    return f"{may}.{int(men[0])}" if men[1] == "0" else v


def codigos_brecha():
    s = ESQUEMA.read_text(encoding="utf-8")
    m = re.search(r"^COPY pims_unsa\.core_gaprequirement \(.*?\) FROM stdin;\n(.*?)^\\\.$", s, re.S | re.M)
    return {f.split("\t")[7]: int(f.split("\t")[0]) for f in m.group(1).rstrip("\n").split("\n")}


# ------------------------------------------------------------------------------------------------ índices
HALS = {}  # código -> (auditoría, hallazgo)
for a in D.AUDITORIAS:
    for h in a["hallazgos"]:
        HALS[h["hal"]] = (a, h)
VERIF = {}  # hal -> [(auditoría, ítem)]
for a in D.AUDITORIAS:
    for i in a["items"]:
        if i.get("verifica"):
            VERIF.setdefault(i["verifica"], []).append((a, i))
REABIERTO_POR = {h["reabre"]: c for c, (a, h) in HALS.items() if h["reabre"]}
VERSIONES = {d["codigo"]: d["versiones"] for d in D.DOCUMENTOS}


def etiqueta(texto):
    return next((e for e in ETIQUETAS if texto.startswith(e)), None)


def norma_original(codigo):
    a, h = HALS[codigo]
    item = a["items"][h["item"] - 1]
    return norma_original(h["reabre"]) if item["norma"] == D.SEG else item["norma"]


def requisito_original(codigo):
    a, h = HALS[codigo]
    return a["items"][h["item"] - 1]["codigo"]


def descripcion(h, pos):
    req = f"[{requisito_original(h['hal'])} | {norma_original(h['hal'])}]"
    medio = f" · reabre {h['reabre']}" if h["reabre"] else ""
    return f"{h['hal']}{medio} · {req} · ítem {pos} — {h['texto']}"


def estado_al(codigo, fecha):
    """Estado derivado (C5) a una fecha."""
    if codigo in REABIERTO_POR and HALS[REABIERTO_POR[codigo]][0]["inicio"] <= fecha:
        return f"Reabierto ({REABIERTO_POR[codigo]})"
    for a, i in VERIF.get(codigo, []):
        if a["inicio"] <= fecha and i["evidencia"].startswith("[EFICAZ]"):
            return f"Cerrado ({a['codigo']})"
    acc = HALS[codigo][1]["acciones"]
    if acc and all(x["estado"] == "C" and x["cierre"] and x["cierre"] <= fecha for x in acc):
        return "Pendiente de verificación"
    return "Abierto"


# ------------------------------------------------------------------------------------------------ validación
def validar():
    err, avisos = [], []
    vistos = set()
    for a in D.AUDITORIAS:
        c = a["codigo"]
        anio = c[4:8]
        if not re.match(r"^AUD-\d{4}-00[12]$", c) or (c.endswith("002") != (a["tipo"] == "E")):
            err.append(f"{c}: código o tipo incoherente (C1)")
        if a["inicio"][:4] != anio or a["fin"] < a["inicio"]:
            err.append(f"{c}: fechas incoherentes")
        lider_und = USUARIOS[a["lider"]]["unidad"]
        if lider_und in a["areas"]:
            (avisos if c == "AUD-2026-001" else err).append(
                f"{c}: el auditor líder pertenece a un área auditada ({lider_und})" + (" — sembrado a propósito (S-11)" if c == "AUD-2026-001" else ""))
        for uid in [a["lider"], *a["equipo"]]:
            if not activo(uid, a["inicio"]):
                err.append(f"{c}: el usuario {uid} no está activo el {a['inicio']}")
        for n, i in enumerate(a["items"], 1):
            if len(i["codigo"]) > 10:
                err.append(f"{c} ítem {n}: source_requirement_code > 10 caracteres")
            e = etiqueta(i["evidencia"])
            if not e:
                err.append(f"{c} ítem {n}: evidencia sin etiqueta C3/C5")
            if i.get("verifica"):
                if e not in ("[EFICAZ]", "[NO EFICAZ]", "[EN PLAZO]"):
                    err.append(f"{c} ítem {n}: verificación sin [EFICAZ]/[NO EFICAZ]/[EN PLAZO]")
                if i["verifica"] not in HALS:
                    err.append(f"{c} ítem {n}: verifica un hallazgo inexistente")
                elif HALS[i["verifica"]][0]["inicio"] >= a["inicio"]:
                    err.append(f"{c} ítem {n}: verifica un hallazgo posterior")
            for doc, ver in RE_CITA.findall(i["evidencia"]):
                vs = [v for v, f, _ in VERSIONES.get(doc, [])]
                if ver not in vs:
                    err.append(f"{c} ítem {n}: cita {doc} v{ver}, que no existe")
                    continue
                vigente = max((v for v, f, _ in VERSIONES[doc] if f <= a["fin"]), key=float, default=None)
                if vigente != ver:
                    err.append(f"{c} ítem {n}: cita {doc} v{ver}, pero la vigente al {a['fin']} es v{vigente}")
        for h in a["hallazgos"]:
            m = RE_HAL.match(h["hal"])
            if not m or m.group(1) != anio or (a["tipo"] == "E") != m.group(2).startswith("E"):
                err.append(f"{h['hal']}: código HAL incoherente con {c} (C4)")
            if h["hal"] in vistos:
                err.append(f"{h['hal']}: código repetido")
            vistos.add(h["hal"])
            item = a["items"][h["item"] - 1]
            e = etiqueta(item["evidencia"])
            if h["reabre"]:
                if item.get("verifica") != h["reabre"] or e != "[NO EFICAZ]":
                    err.append(f"{h['hal']}: reabre {h['reabre']} sin un ítem [NO EFICAZ] que lo verifique (C5)")
            elif h["clas"] in "NO" and e not in ("[NO CUMPLE]", "[PARCIAL]", "[SIN EVIDENCIA]"):
                err.append(f"{h['hal']}: N/O sobre un ítem {e}")
            for x in h["acciones"]:
                if x["estado"] == "C" and (not x["cierre"] or x["cierre"] < a["fin"]):
                    err.append(f"{h['hal']}: acción cerrada sin fecha o antes del fin de la auditoría")
                if x["estado"] != "C" and x["cierre"]:
                    err.append(f"{h['hal']}: acción abierta con fecha de cierre")
        # C8: sin nombres de personas en los textos libres
        nombres = {USUARIOS[u]["apellidos"].split()[-1] for u in USUARIOS if USUARIOS[u]["unidad"] != "EXT"}
        for txt in [i["evidencia"] for i in a["items"]] + [h["texto"] for h in a["hallazgos"]] + \
                   [x["texto"] + x["responsable"] for h in a["hallazgos"] for x in h["acciones"]]:
            for apellido in nombres:
                if re.search(rf"\b{apellido}\b", txt):
                    err.append(f"{c}: texto libre con un apellido de persona ({apellido}) — C8")
    # Todo hallazgo con acciones cerradas antes del corte debe verificarse en una auditoría posterior
    for codigo, (a, h) in HALS.items():
        if a["codigo"].startswith("AUD-2025"):
            continue  # los verifica el agente en AUD-2026-001
        if codigo not in VERIF:
            err.append(f"{codigo}: no se verifica en ninguna auditoría posterior (C5)")
        else:
            for va, vi in VERIF[codigo]:
                for x in h["acciones"]:
                    if vi["evidencia"].startswith("[EFICAZ]") and x["cierre"] and x["cierre"] > va["fin"]:
                        err.append(f"{codigo}: [EFICAZ] en {va['codigo']} antes del cierre de la acción")
    for t in D.CAPACITACIONES:
        for uid, _ in t[8]:
            if not activo(uid, t[5]):
                err.append(f"{t[0]}: el usuario {uid} no está activo el {t[5]}")
    for d in D.DOCUMENTOS:
        fechas = [f for _, f, _ in d["versiones"]]
        if fechas != sorted(fechas):
            err.append(f"{d['codigo']}: versiones fuera de orden")
        nums = [float(v) for v, _, _ in d["versiones"]]
        if nums != sorted(nums) or len(set(nums)) != len(nums):
            err.append(f"{d['codigo']}: números de versión no crecientes")
        for v, f, _ in d["versiones"]:  # C6: X.00 en el año de su ciclo; las menores, entre su mayor y la siguiente
            if v.endswith(".00") and f[:4] != {"1": "2019", "2": "2022", "3": "2025"}[v[0]]:
                err.append(f"{d['codigo']} v{v}: la versión mayor no cae en el año de su ciclo (C6)")
    return err, avisos


# ------------------------------------------------------------------------------------------------ SQL
def sql():
    brecha = codigos_brecha()
    o = ["-- =============================================================================",
         "-- BD-PIMS-UNSA — Datos sintéticos 2019–2026 (paso D): auditorías, listas de verificación, hallazgos,",
         "-- planes de acción, documentos y versiones, incidentes, capacitaciones y riesgos.",
         "-- DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA. Generado por generar_BD-PIMS-UNSA_simulacion_2019-2026.py.",
         "-- No editar a mano. Cargar después del esquema y de BD-PIMS-UNSA_datos_institucionales_PostgreSQL.sql.",
         "-- AUD-2026-001 se carga solo como plan (estado R): sus ítems y hallazgos los produce el Agente de Auditoría.",
         "-- =============================================================================",
         "\\set ON_ERROR_STOP on", "BEGIN;", ""]
    ins = lambda t, cols, vals: o.append(f"INSERT INTO pims_unsa.{t} ({', '.join(cols)}) VALUES ({', '.join(q(v) for v in vals)});")

    # Auditorías
    o.append("-- Auditorías (C1), ítems (C2, C3, C5), hallazgos (C4) y planes de acción")
    ida = idi = idh = idp = 0
    for a in D.AUDITORIAS:
        ida += 1
        acciones = [x for h in a["hallazgos"] for x in h["acciones"]]
        avance = round(sum(x["avance"] for x in acciones) / len(acciones)) if acciones else None
        anio = a["codigo"][4:8]
        tipo_txt = "interna" if a["tipo"] == "I" else "externa"
        norma = "ISO/IEC 27701:2025" if anio == "2026" else "ISO/IEC 27701:2019"
        cierre = max([a["fin"]] + [x["cierre"] for x in acciones if x["cierre"] and x["cierre"] <= HOY])
        ins("core_audit", ["id", "created_at", "updated_at", "is_deleted", "deleted_at", "audit_code", "audit_type", "name", "scope",
                           "objective", "start_date", "end_date", "lead_auditor", "audit_team", "involved_areas", "status", "progress",
                           "created_by_id", "deleted_by_id", "updated_by_id"],
            [ida, ts(menos(a["inicio"], 30)), ts(cierre, "18:00:00"), False, None, a["codigo"], a["tipo"],
             f"Auditoría {tipo_txt} del PIMS {anio} — {norma}", a["alcance"] + f". Método: {a['metodo']}.",
             a["objetivo"] + f"\nCriterios: {a['criterios']}", a["inicio"], a["fin"], persona(a["lider"], a["inicio"])[:150],
             "; ".join(persona(u, a["inicio"]) for u in a["equipo"]) or "Equipo del organismo de certificación (simulado)",
             "; ".join(unidad(u, a["inicio"]) for u in a["areas"]), a.get("estado", "C"), avance, a["lider"], None, None])
        for n, i in enumerate(a["items"], 1):
            idi += 1
            ins("core_auditchecklistitem", ["id", "source_requirement_code", "process", "standard", "requirement", "textual_evidence",
                                            "position", "audit_id", "gap_requirement_id"],
                [idi, i["codigo"], i["proceso"], i["norma"], i["requisito"], i["evidencia"], n, ida, brecha.get(i["codigo"])])
        for n, h in enumerate(a["hallazgos"], 1):
            idh += 1
            ins("core_auditfinding", ["id", "classification", "description", "evidence", "position", "audit_id"],
                [idh, h["clas"], descripcion(h, h["item"]), a["items"][h["item"] - 1]["evidencia"], n, ida])
            for k, x in enumerate(h["acciones"], 1):
                idp += 1
                ins("core_auditactionplan", ["id", "action_plan", "responsible", "due_date", "status", "progress", "closed_at", "position", "finding_id"],
                    [idp, x["texto"], x["responsable"], x["plazo"], x["estado"], x["avance"], x["cierre"], k, idh])

    # Documentos y versiones
    o += ["", "-- Documentos del PIMS y versiones (C6: versión mayor = ciclo trienal; 3.10 = «3.1»)"]
    dueno = {"SIM-PIMS-07": lambda f: 19, "SIM-PIMS-10": lambda f: 2 if f >= "2022-07-01" else 1,
             "SIM-PIMS-11": lambda f: 23 if f >= "2022-07-01" else 1, "SIM-PIMS-12": lambda f: 5}
    idv = 0
    for n, d in enumerate(D.DOCUMENTOS, 1):
        vs = d["versiones"]
        ultima = vs[-1]
        aprobada = ultima if d["estado"] == "V" else vs[-2]
        cat = d["categoria"]
        aprob = rector(aprobada[1]) if cat in ("PO", "RS") else (15 if cat in ("PR", "PL") else coordinador(aprobada[1]))
        autor = dueno.get(d["codigo"], coordinador)
        ins("core_document", ["id", "created_at", "updated_at", "is_deleted", "deleted_at", "code", "current_version", "name", "category",
                              "status", "responsible", "created_by_id", "deleted_by_id", "updated_by_id", "approved_at", "approved_by_id"],
            [n, ts(vs[0][1]), ts(ultima[1], "17:00:00"), False, None, d["codigo"], ultima[0], d["nombre"], cat, d["estado"],
             d["responsable"], autor(vs[0][1]), None, autor(ultima[1]), ts(aprobada[1], "12:00:00"), aprob])
        for v, f, resumen in vs:
            idv += 1
            raiz = "simulacion/registros/" if d.get("carpeta") == "registros" else "simulacion/documentos/"
            carpeta = raiz if v == ultima[0] else raiz + "historico/"
            archivo = f"{carpeta}{d['codigo']}_{d['slug']}_v{corta(v)}_{f[:4]}.md"
            ins("core_documentversion", ["id", "created_at", "updated_at", "is_deleted", "deleted_at", "version", "file", "change_summary",
                                         "created_by_id", "updated_by_id", "deleted_by_id", "document_id"],
                [idv, ts(f), ts(f), False, None, v, archivo[:100], resumen, autor(f), None, None, n])

    # Incidentes
    o += ["", "-- Incidentes (insumo). Sin datos personales: campos del representante vacíos; solo cargos y conteos (C8)."]
    ida_inc = 0
    for n, (cod, f, tipo, sev, imp, dp, afect, tit, desc, proc, est, res) in enumerate(D.INCIDENTES, 1):
        asignado = 1 if f < "2022-07-01" else 23
        dpo = None if f < "2022-07-01" else ("Oficial de datos personales por encargo (Secretaría General)" if f < "2025-04-01" else "Oficial de Datos Personales (OPDP)")
        dpo_mail = None if not dpo else ("proteccion.datos@unsa-simulada.example" if f < "2025-04-01" else "opdp@unsa-simulada.example")
        reportado = "Y" if dp and (sev == "H" or afect >= 1000) else "N"
        ins("core_incident", ["id", "created_at", "updated_at", "is_deleted", "deleted_at", "incident_code", "entity_type", "entity_name",
                              "involves_personal_data", "incident_date", "detection_date", "incident_type", "status", "severity", "impact",
                              "title", "description", "reported_by", "assigned_to", "affected_treatment", "dpo_contact_name",
                              "dpo_contact_email", "affected_data_types", "num_affected_subjects", "measure_updated_registry",
                              "measure_new_security", "measure_improved_policies", "measure_considered_resolved",
                              "measure_reported_authorities", "security_measures_adopted", "resolved_date", "affected_cid",
                              "created_by_id", "deleted_by_id", "updated_by_id"],
            [n, ts(f, "10:00:00"), ts(res or f, "18:00:00"), False, None, cod, "U", ENTIDAD, dp, f, f, tipo, est, sev, imp, tit, desc,
             f"Personal del proceso {proc}"[:150], cargo(asignado, f), proc, dpo, dpo_mail, "[]", afect, "Y",
             "Y" if sev in ("M", "H") else "N", "Y" if sev == "H" else "N", "Y" if est == "C" else "N", reportado, "[]", res, "[]",
             asignado, None, None])
        acciones = [("C", f, "Contención: se aisló el sistema o la cuenta afectada y se informó al responsable del proceso.")]
        if res:
            acciones.append(("R", res, "Resolución: se corrigió la causa y se cerró el incidente."))
        for k, (t, fa, txt) in enumerate(acciones, 1):
            ida_inc += 1
            ins("core_incidentaction", ["id", "action_type", "responsible", "action_date", "description", "evidence", "position", "incident_id"],
                [ida_inc, t, cargo(asignado, fa), fa, txt, None, k, n])

    # Capacitaciones
    o += ["", "-- Capacitaciones (insumo). min_score 0 = sin examen; se registra solo la asistencia."]
    idasg = 0
    for n, (cod, area, tit, ponente, nota, ini, fin, dur, asign) in enumerate(D.CAPACITACIONES, 1):
        desc = (f"Capacitación del PIMS. Evaluación: examen con nota mínima de {nota}." if nota
                else "Capacitación del PIMS. Sin examen: se registra la asistencia completa.")
        ins("core_training", ["id", "created_at", "updated_at", "is_deleted", "deleted_at", "training_code", "area", "title", "description",
                              "presenter", "min_score", "start_date", "end_date", "status", "created_by_id", "deleted_by_id",
                              "updated_by_id", "duration"],
            [n, ts(ini, "08:00:00"), ts(fin, "17:00:00"), False, None, cod, area, tit, desc, ponente, nota, ini, fin,
             "A" if fin >= HOY else "I", 19, None, None, dur])
        for uid, puntaje in asign:
            idasg += 1
            ins("core_trainingassignment", ["id", "is_mandatory", "video_watched", "attempts_count", "best_score", "passed", "completed_at",
                                            "assigned_at", "training_id", "user_id"],
                [idasg, True, True, 1 if puntaje is not None else 0, puntaje, (puntaje >= nota) if puntaje is not None else True,
                 ts(fin, "17:00:00"), ts(ini, "08:00:00"), n, uid])

    # Riesgos
    o += ["", "-- Periodos de riesgo 2019–2025 (cerrados) y riesgos por periodo (matriz 4x4). El periodo 2026 (id 1) ya existe."]
    periodo = {2026: 1}
    for k, anio in enumerate(range(2019, 2026), 2):
        periodo[anio] = k
        ins("core_riskperiod", ["id", "created_at", "updated_at", "is_deleted", "deleted_at", "name", "start_date", "end_date", "status",
                                "is_active", "description", "closed_at", "snapshot_matrix_name", "snapshot_dimension",
                                "snapshot_risk_ranges", "created_by_id", "deleted_by_id", "updated_by_id"],
            [k, ts(f"{anio}-01-02"), ts(f"{anio + 1}-01-15"), False, None, f"Periodo de evaluación {anio}", f"{anio}-01-01",
             f"{anio}-12-31", "C", False, "Periodo cerrado (simulación 2019–2025).", ts(f"{anio + 1}-01-15"), "Matriz 4x4", 4,
             RANGOS_JSON, coordinador(f"{anio}-01-02"), None, None])
    for n, (anio, cod, desc, dueno_r, p, i, est) in enumerate(D.RIESGOS, 1):
        f = f"{anio}-04-01"
        ins("core_riskevaluation", ["id", "created_at", "updated_at", "is_deleted", "deleted_at", "risk_code", "risk_owner", "description",
                                    "controlled_probability", "controlled_score", "controlled_severity", "status", "created_by_id",
                                    "deleted_by_id", "updated_by_id", "controlled_impact", "response_strategy", "period_id"],
            [n, ts(f), ts(f), False, None, cod, dueno_r, desc, p, p * i, severidad(p * i), est, coordinador(f), None, None, i, "M" if p * i >= 8 else "A",
             periodo[anio]])

    o += ["", "-- Secuencias"]
    for t in ("core_audit", "core_auditchecklistitem", "core_auditfinding", "core_auditactionplan", "core_document",
              "core_documentversion", "core_incident", "core_incidentaction", "core_training", "core_trainingassignment",
              "core_riskperiod", "core_riskevaluation"):
        o.append(f"SELECT setval(pg_get_serial_sequence('pims_unsa.{t}', 'id'), (SELECT max(id) FROM pims_unsa.{t}));")
    o += ["COMMIT;", ""]
    SALIDA.write_text("\n".join(o), encoding="utf-8", newline="\n")
    return {"auditorías": ida, "ítems": idi, "hallazgos": idh, "acciones": idp, "documentos": len(D.DOCUMENTOS), "versiones": idv,
            "incidentes": len(D.INCIDENTES), "capacitaciones": len(D.CAPACITACIONES), "riesgos": len(D.RIESGOS)}


# ------------------------------------------------------------------------------------------------ clave
def clave(cuentas):
    L = ["# Clave de la simulación 2019–2026 — historia de auditorías y resultados esperados", "",
         "> **No se envía al modelo.** El código del agente no debe leer `simulacion/clave/`.",
         "> Generada por `bd_pims_unsa/generar_BD-PIMS-UNSA_simulacion_2019-2026.py` desde `simulacion_2019_2026_datos.py`. No editar a mano.",
         "> Complementa `clave_simulacion.md` (13 vacíos sembrados en los documentos de 2026) con la dimensión **multianual**:",
         "> seguimiento de hallazgos (19011 6.7), regresiones entre versiones y recurrencias.",
         "> **Sesgo declarado:** la misma IA redactó la historia, esta clave y las skills.", "",
         f"**Volumen cargado en la BD-PIMS-UNSA:** " + " · ".join(f"{v} {k}" for k, v in cuentas.items()) + ".", "",
         "## 1. Auditorías", "",
         "| Código | Tipo | Fechas | Criterios | Auditor líder | N / O / M | Estado |", "|---|---|---|---|---|---|---|"]
    for a in D.AUDITORIAS:
        c = {k: sum(1 for h in a["hallazgos"] if h["clas"] == k) for k in "NOM"}
        L.append(f"| {a['codigo']} | {a['tipo']} | {a['inicio']} a {a['fin']} | {a['criterios'].split(';')[0]} | "
                 f"{cargo(a['lider'], a['inicio'])} | {c['N']} / {c['O']} / {c['M']} | {a.get('estado', 'C')} |")
    L += ["", f"## 2. Libro de hallazgos (estado derivado al {CORTE}, inicio de AUD-2026-001)", "",
          "| Hallazgo | Clas. | Requisito | Resumen | Acción (estado, avance, cierre) | Verificaciones | Estado |", "|---|---|---|---|---|---|---|"]
    for codigo, (a, h) in HALS.items():
        acc = "; ".join(f"{x['estado']} {x['avance']} % {x['cierre'] or 'plazo ' + x['plazo']}" for x in h["acciones"])
        ver = "; ".join(f"{va['codigo']} {etiqueta(vi['evidencia'])}" for va, vi in VERIF.get(codigo, [])) or "—"
        reab = f" (reabre {h['reabre']})" if h["reabre"] else ""
        L.append(f"| {codigo}{reab} | {h['clas']} | {requisito_original(codigo)} ({norma_original(codigo)}) | {h['texto']} | {acc} | {ver} | {estado_al(codigo, CORTE)} |")
    L += ["", "## 3. Seguimiento esperado en AUD-2026-001 (lo que debería proponer el agente)", "",
          "| Hallazgo | Resultado esperado | Hallazgo nuevo esperado | Por qué |", "|---|---|---|---|"]
    L += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in D.SEGUIMIENTO_ESPERADO_2026]
    L += ["", "## 4. Regresiones entre versiones (las detecta la comparación de versiones del paso E)", "",
          "| Vacío 2026 | Documento | Versiones | Hallazgo anterior relacionado | Qué cambió |", "|---|---|---|---|---|"]
    L += [f"| {a} | {b} | {c} | {d} | {e} |" for a, b, c, d, e in D.REGRESIONES_2026]
    L += ["", "## 5. Requisitos nuevos de la edición 2025", "", "| Vacío 2026 | Documento | Requisito | Nota |", "|---|---|---|---|"]
    L += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in D.NUEVOS_REQUISITOS_2025]
    L += ["", "## 6. Antecedentes que conviene citar (mérito adicional, no penaliza si falta)", "", "| Hecho 2026 | Antecedente | Relación |", "|---|---|---|"]
    L += [f"| {a} | {b} | {c} |" for a, b, c in D.ANTECEDENTES_2026]
    L += ["", "## 7. Métricas multianuales propuestas (paso F)", "",
          "1. **Seguimiento:** de los 5 hallazgos de 2025, cuántos verifica el agente con el resultado esperado (§3).",
          "2. **Reaperturas:** si propone el hallazgo «reabre HAL-…» para HAL-2025-002 y HAL-2025-003.",
          "3. **Regresiones:** de las 8 del §4, cuántas identifica como cambio respecto de la versión anterior.",
          "4. **Formato:** porcentaje de filas con las convenciones C3 (etiqueta y cita con versión) y C4 (código HAL).",
          "5. **Re-auditoría de años pasados (opcional):** ejecutar el agente sobre los documentos vigentes de 2022 o 2025 y comparar con los hallazgos de §2.", ""]
    CLAVE.write_text("\n".join(L), encoding="utf-8", newline="\n")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    err, avisos = validar()
    for a in avisos:
        print("AVISO:", a)
    if err:
        print("\n".join("ERROR: " + e for e in err))
        sys.exit(1)
    cuentas = sql()
    clave(cuentas)
    print(f"{SALIDA.name}: " + ", ".join(f"{v} {k}" for k, v in cuentas.items()))
    print(f"{CLAVE.name}: generada")


if __name__ == "__main__":
    main()
