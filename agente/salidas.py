"""Archivos de salida del agente, en los formatos de formatos_salida_agente/ (campos del Sistema PIMS-UNSA)."""

import csv
import re
from pathlib import Path

from agente.verificar import RESULTADOS

NORMA = "ISO/IEC 27701:2025"


def _csv(ruta: Path, cabecera: list[str], filas: list[list]) -> None:
    with ruta.open("w", encoding="utf-8-sig", newline="") as f:  # utf-8-sig: Excel lee bien las tildes
        w = csv.writer(f)
        w.writerow(cabecera)
        w.writerows(filas)


def _tabla(cabecera: list[str], filas: list[list]) -> str:
    l = ["| " + " | ".join(cabecera) + " |", "|" + "---|" * len(cabecera)]
    l += ["| " + " | ".join(str(x).replace("|", "/") for x in f) + " |" for f in filas]
    return "\n".join(l)


def conteos(resultados: list[dict]) -> dict[str, int]:
    return {r: sum(1 for x in resultados if x["resultado"] == r) for r in RESULTADOS}


def lista_verificacion(carpeta: Path, plan: dict, resultados: list[dict]) -> None:
    cab = ["N.°", "Código de requisito", "Proceso", "Norma", "Requisito", "Evidencia encontrada",
           "Resultado propuesto", "Alerta del verificador", "Elementos (detalle)"]
    filas = [[n, r["id"], r["proceso"], NORMA, r["requisito"], r["evidencia"], r["resultado"],
              " / ".join(r.get("alertas", [])) or "—", r["elementos_texto"]]
             for n, r in enumerate(resultados, start=1)]
    if any("origen" in r for r in resultados):  # agente v0.3: segunda pasada y ajuste del verificador
        cab += ["Resultado del modelo (1.ª pasada)", "Origen del resultado"]
        for f, r in zip(filas, resultados):
            f += [r.get("resultado_modelo", r["resultado"]), r.get("origen", "1.ª pasada")]
    _csv(carpeta / "lista_verificacion.csv", cab, filas)
    (carpeta / "lista_verificacion.md").write_text(
        f"# Lista de verificación — {plan['codigo']}\n\n> Propuesta del agente: el equipo auditor revisa cada "
        "resultado antes de cargarlo en el Sistema PIMS-UNSA (columnas 1 a 6).\n\n" + _tabla(cab, filas) + "\n", encoding="utf-8")


def _cod(h: dict) -> str:
    return h.get("codigo") or h["id"]


def hallazgos_y_planes(carpeta: Path, plan: dict, hallazgos: list[dict], planes: dict) -> None:
    con_reabre = any("reabre" in h for h in hallazgos)
    cab_h = ["N.°", "Clasificación", "Requisitos", "Descripción", "Evidencia", "Revisión del auditor"]
    fh = [[_cod(h), h["clasificacion"], h["requisitos"], h["descripcion"], h["evidencia"], ""] for h in hallazgos]
    if con_reabre:  # agente v0.5: seguimiento entre auditorías (C5)
        cab_h.insert(2, "Reabre")
        for f, h in zip(fh, hallazgos):
            f.insert(2, h.get("reabre") or "—")
    cab_p = ["Hallazgo", "Corrección inmediata", "Acción correctiva", "Responsable", "Fecha compromiso",
             "Verificación de eficacia", "Estado", "Avance"]
    codigos = {h["id"]: _cod(h) for h in hallazgos}
    fp = [[codigos.get(p["id"], p["id"]), p["correccion"], p["accion"], p["responsable"], p["fecha"], p["eficacia"],
           p["estado"], p["avance"]] for p in planes.values()]
    _csv(carpeta / "hallazgos.csv", cab_h, fh)
    _csv(carpeta / "plan_accion.csv", cab_p, fp)
    aviso = "> Propuesta del agente: clasificación, responsables y fechas los confirma el equipo auditor.\n\n"
    (carpeta / "hallazgos.md").write_text(f"# Hallazgos — {plan['codigo']}\n\n{aviso}{_tabla(cab_h, fh)}\n", encoding="utf-8")
    (carpeta / "plan_accion.md").write_text(f"# Planes de acción — {plan['codigo']}\n\n{aviso}{_tabla(cab_p, fp)}\n",
                                            encoding="utf-8")


def seguimiento(carpeta: Path, plan: dict, verifs: list[dict]) -> None:
    """Verificación de los hallazgos de auditorías anteriores (19011 6.7; C5)."""
    cab = ["Hallazgo", "Auditoría", "Clasificación", "Requisito (edición)", "Acción comprometida", "Responsable",
           "Plazo", "Resultado", "Evidencia", "Origen del resultado", "Reapertura"]
    filas = [[v["codigo"], v["auditoria"], v["clasificacion_original"], f"{v['requisito']} ({v['edicion']})",
              v["accion"], v["responsable"], v["plazo"], f"[{v['etiqueta']}]", v["evidencia"], v["origen"],
              v.get("reabierto_como") or ("—" if v["etiqueta"] != "NO EFICAZ" else f"Sí ({v['clasificacion_reapertura']})")]
             for v in verifs]
    _csv(carpeta / "seguimiento.csv", cab, filas)
    (carpeta / "seguimiento.md").write_text(
        f"# Seguimiento de hallazgos anteriores — {plan['codigo']}\n\n"
        "> ISO 19011:2026 6.7 e ISO/IEC 27701:2025 10.2. [EN PLAZO] y [NO EFICAZ] por acción vencida los decide el "
        "programa con `core_auditactionplan`; la eficacia de las acciones cerradas la propone SK-02 con los documentos "
        "vigentes. El equipo auditor confirma cada resultado.\n\n" + (_tabla(cab, filas) if filas else "Ningún hallazgo por verificar.") + "\n",
        encoding="utf-8")


ETIQUETA_C3 = {"Conforme": "CUMPLE", "N": "NO CUMPLE", "O": "PARCIAL", "M": "CUMPLE", "Sin evidencia": "SIN EVIDENCIA"}


def _q(x) -> str:
    return "NULL" if x is None or x == "" else "'" + str(x).replace("'", "''") + "'"


def con_version(texto: str, versiones: dict[str, str]) -> str:
    """C3: cada cita lleva el código del documento y su versión (C6, p. ej., «SIM-PIMS-09 v3.10»)."""
    for cod, ver in versiones.items():
        texto = re.sub(re.escape(cod) + r"(?![\w-]| v\d)", f"{cod} v{ver}", texto)
    return texto


def carga_bd(carpeta: Path, plan: dict, resultados: list[dict], verifs: list[dict], hallazgos: list[dict],
             planes: dict, versiones: dict[str, str], limpiar=lambda t: t) -> None:
    """carga_BD-PIMS-UNSA.sql: ítems, hallazgos y planes de acción de la auditoría en las tablas del Sistema
    PIMS-UNSA, con las convenciones C2 (standard), C3 (etiqueta y versión), C4 (HAL-…), C5 (seguimiento) y C8
    (sin nombres: limpiar() los cambia por cargos). Es una propuesta: se carga después de la revisión del equipo."""
    aud = f"(SELECT id FROM pims_unsa.core_audit WHERE audit_code = {_q(plan['codigo'])})"
    t = lambda x: limpiar(con_version(str(x or ""), versiones))  # noqa: E731
    l = ["-- =============================================================================",
         f"-- BD-PIMS-UNSA — Resultados propuestos por el Agente de Auditoría para {plan['codigo']}.",
         "-- DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA. Generado por agente/salidas.py (no editar a mano).",
         "-- PROPUESTA: cargar solo después de que el equipo auditor revise y apruebe los resultados.",
         "-- Se carga después de las tres capas de bd_pims_unsa/ (esquema, datos institucionales, simulación).",
         "-- Convenciones C2–C8: bd_pims_unsa/BD-PIMS-UNSA_Convenciones_de_registro_de_auditoria.md",
         "-- =============================================================================", "", "BEGIN;", "",
         "-- Ítems de la lista de verificación (C2, C3)"]
    pos, n = {}, 0
    for r in resultados:
        n += 1
        pos[r["id"]] = n
        l.append("INSERT INTO pims_unsa.core_auditchecklistitem (source_requirement_code, process, standard, requirement, "
                 "textual_evidence, position, audit_id, gap_requirement_id) VALUES ("
                 f"{_q(r['id'][:10])}, {_q(r['proceso'][:200])}, 'ISO/IEC 27701:2025', {_q(r['requisito'])}, "
                 f"{_q('[' + ETIQUETA_C3.get(r['resultado'], 'SIN EVIDENCIA') + '] ' + t(r['evidencia']))}, {n}, {aud}, "
                 f"(SELECT id FROM pims_unsa.core_gaprequirement WHERE requirement_code = {_q(r['id'][:10])} ORDER BY id LIMIT 1));")
    l += ["", "-- Seguimiento de hallazgos anteriores (C5)"]
    for v in verifs:
        if v["etiqueta"] not in ("EFICAZ", "NO EFICAZ", "EN PLAZO"):
            continue
        n += 1
        pos[v["codigo"]] = n
        l.append("INSERT INTO pims_unsa.core_auditchecklistitem (source_requirement_code, process, standard, requirement, "
                 "textual_evidence, position, audit_id, gap_requirement_id) VALUES ("
                 f"{_q(v['requisito'][:10])}, 'Seguimiento de hallazgos anteriores', 'Seguimiento ISO 19011 6.7', "
                 f"{_q('Verificación de ' + v['codigo'] + ': ' + v['descripcion'])}, "
                 f"{_q('[' + v['etiqueta'] + '] ' + t(v['evidencia']))}, {n}, {aud}, NULL);")
    l += ["", "-- Hallazgos (C4) y planes de acción"]
    for k, h in enumerate(hallazgos, start=1):
        p = planes.get(h["id"])
        item = pos.get(h["requisito_id"]) or pos.get(h.get("reabre") or "") or 0
        tag = h.get("etiqueta_item") or "NO CUMPLE"
        desc = (f"{h['codigo']} · " + (f"reabre {h['reabre']} · " if h.get("reabre") else "")
                + f"[{h['requisito_id'][:10]} | {h['edicion']}] · ítem {item} — {t(h['descripcion'])}")
        ins_h = ("INSERT INTO pims_unsa.core_auditfinding (classification, description, evidence, position, audit_id) "
                 f"VALUES ({_q(h['clasificacion'])}, {_q(desc)}, {_q('[' + tag + '] ' + t(h['evidencia']))}, {k}, {aud})")
        if not p:
            l.append(ins_h + ";")
            continue
        accion = (f"Corrección: {p['correccion']} Acción correctiva: {p['accion']} "
                  f"Verificación de eficacia: {p['eficacia']}")
        l.append(f"WITH h AS ({ins_h} RETURNING id)\n  INSERT INTO pims_unsa.core_auditactionplan (action_plan, "
                 "responsible, due_date, status, progress, closed_at, position, finding_id) "
                 f"SELECT {_q(t(accion))}, {_q(t(p['responsable'])[:150])}, {_q(p['fecha'])}, 'O', 0, NULL, 1, id FROM h;")
    l += ["", "COMMIT;", ""]
    (carpeta / "carga_BD-PIMS-UNSA.sql").write_text("\n".join(l), encoding="utf-8")


def pruebas_registros(carpeta: Path, plan: dict, pruebas: list[dict]) -> None:
    """pruebas_registros.csv (resumen) y pruebas_registros.md (detalle que recibió el modelo). Agente v0.7."""
    _csv(carpeta / "pruebas_registros.csv",
         ["Código", "Prueba", "Tabla de la BD", "Requisitos", "Consulta", "Población", "Excepciones", "Resultado"],
         [[p["codigo"], p["titulo"], p["tabla"], ", ".join(p["requisitos"]), p["consulta"], p["poblacion"],
           ", ".join(p["excepciones"]) or "—", p["resultado"]] for p in pruebas])
    (carpeta / "pruebas_registros.md").write_text(
        f"# Pruebas sobre registros — {plan['codigo']}\n\nPreparadas sin IA por `agente/registros.py` a partir de la "
        "BD-PIMS-UNSA. Solo códigos, fechas, cargos y conteos: ningún dato personal de los titulares.\n\n"
        + "\n\n---\n\n".join(p["texto"].strip() for p in pruebas) + "\n", encoding="utf-8")


def informe(carpeta: Path, plan: dict, resultados: list[dict], hallazgos: list[dict], planes: dict,
            conclusiones: str, n_obs: int, verifs: list[dict] | None = None, comparaciones: list[dict] | None = None,
            ia: dict | None = None, pruebas: list[dict] | None = None) -> None:
    """verifs, comparaciones e ia: agente v0.5 (seguimiento, comparación entre versiones y uso de IA, 42001).
    pruebas: agente v0.7 (pruebas sobre registros de la BD)."""
    c = conteos(resultados)
    cl = {k: sum(1 for h in hallazgos if h["clasificacion"] == k) for k in "NOM"}
    num = iter(range(1, 30))
    l = [f"# Informe de auditoría interna del PIMS — {plan['codigo']}", "",
         "> **Borrador generado por el agente de evidencias y auditoría.** Debe revisarlo y aprobarlo el auditor "
         f"líder. Verificación automática: {n_obs} observaciones (ver `verificacion.md`).", "",
         "| | |", "|---|---|",
         f"| Auditoría | {plan['codigo']} — {plan['nombre']} |", f"| Tipo | {'Interna' if plan['tipo'] == 'I' else 'Externa'} |",
         f"| Fechas | {plan['inicio']} a {plan['fin']} |", f"| Auditor líder | {plan['auditor_lider']} |",
         f"| Equipo auditor | {plan['equipo']} |", f"| Destinatarios | {plan['destinatarios']} |", "",
         f"## {next(num)}. Objetivo, alcance y criterios", "", f"- **Objetivo:** {plan['objetivo']}",
         f"- **Alcance:** {plan['alcance']}", f"- **Criterios:** {plan['criterios']}", "",
         f"## {next(num)}. Metodología", "",
         "Revisión documental de las evidencias entregadas, con apoyo del agente de IA (skills SK-02 a SK-04, "
         "modelo de Gemini). El agente propuso los resultados; el equipo auditor los revisa."
         + (" Además: seguimiento de los hallazgos anteriores registrados en la BD-PIMS-UNSA y comparación de cada "
            "documento con su versión anterior." if verifs is not None else "")
         + (" Los registros (consentimientos, EIPD, ARCO-P, transferencias e inventario) se probaron con consultas "
            "a la BD-PIMS-UNSA sobre la población completa (ISO 19011 6.4.7); el modelo recibió solo el resultado, "
            "sin datos personales." if pruebas else ""), "",
         f"## {next(num)}. Resumen de resultados", "", "| Resultado | Cantidad |", "|---|---|",
         f"| Requisitos verificados | {len(resultados)} |", f"| Conformes | {c['Conforme']} |",
         f"| Ítems con resultado N / O / M | {c['N']} / {c['O']} / {c['M']} |",
         f"| Sin evidencia suficiente | {c['Sin evidencia']} |",
         f"| Hallazgos redactados N / O / M | {cl['N']} / {cl['O']} / {cl['M']} |"]
    if verifs is not None:
        e = {k: sum(1 for v in verifs if v["etiqueta"] == k) for k in ("EFICAZ", "NO EFICAZ", "EN PLAZO")}
        l += [f"| Hallazgos anteriores verificados (eficaz / no eficaz / en plazo) | {len(verifs)} "
              f"({e['EFICAZ']} / {e['NO EFICAZ']} / {e['EN PLAZO']}) |",
              f"| Hallazgos que reabren uno anterior | {sum(1 for h in hallazgos if h.get('reabre'))} |"]
        l += ["", f"## {next(num)}. Seguimiento de hallazgos anteriores (ISO 19011 6.7)", "",
              _tabla(["Hallazgo", "Auditoría", "Clasif.", "Resultado", "Evidencia", "Origen"],
                     [[v["codigo"], v["auditoria"], v["clasificacion_original"], f"[{v['etiqueta']}]", v["evidencia"],
                       v["origen"]] for v in verifs]) if verifs else "Ningún hallazgo anterior por verificar."]
    l += ["", f"## {next(num)}. Hallazgos", "",
          _tabla(["N.°", "Clasificación", "Requisitos", "Descripción", "Evidencia"],
                 [[_cod(h), h["clasificacion"], h["requisitos"] + (f" (reabre {h['reabre']})" if h.get("reabre") else ""),
                   h["descripcion"], h["evidencia"]] for h in hallazgos]), "",
          f"## {next(num)}. Planes de acción propuestos", "",
          _tabla(["Hallazgo", "Acción correctiva", "Responsable", "Fecha compromiso", "Verificación de eficacia"],
                 [[{h["id"]: _cod(h) for h in hallazgos}.get(p["id"], p["id"]), p["accion"], p["responsable"], p["fecha"],
                   p["eficacia"]] for p in planes.values()]), ""]
    if pruebas:
        l += [f"## {next(num)}. Pruebas sobre registros (sin IA)", "",
              f"Corte de los registros: {pruebas[0]['corte']}. Detalle en "
              "`pruebas_registros.md` y `pruebas_registros.csv`.", "",
              _tabla(["Prueba", "Requisitos", "Población", "Resultado"],
                     [[f"{p['codigo']} {p['titulo'].removeprefix('Prueba sobre registros: ')}", ", ".join(p["requisitos"]),
                       p["poblacion"], p["resultado"]] for p in pruebas]), ""]
    if comparaciones:
        l += [f"## {next(num)}. Cambios respecto de la versión anterior", "",
              "Comparación automática (sin IA); detalle en `comparacion_versiones.md`. Los hallazgos marcados "
              "«regresión» se refieren a requisitos que la versión anterior cubría.", "",
              _tabla(["Documento", "Versiones", "Eliminadas", "Cambiadas", "Agregadas"],
                     [[x["codigo"], f"{x['anterior']} → {x['vigente']}", len(x["eliminadas"]), len(x["modificadas"]),
                       len(x["agregadas"])] for x in comparaciones]), ""]
    l += [f"## {next(num)}. Resumen ejecutivo, conclusiones y limitaciones (redactados por SK-04)", "", conclusiones, ""]
    if ia:
        l += [f"## {next(num)}. Uso de inteligencia artificial en esta auditoría (ISO/IEC 42001:2023)", "",
              "| Control de ISO/IEC 42001 (Tabla A.1) | Cómo se cumple en esta ejecución |", "|---|---|",
              f"| A.4.4 Recursos de herramientas | Modelo {ia['modelo']}; agente v{ia['agente']}; skills {ia['skills']}; temperatura {ia['temperatura']} |",
              f"| A.7.5 Procedencia de los datos | Evidencias: {ia['documentos']} documentos vigentes; registros de la BD-PIMS-UNSA (volcados SQL de `bd_pims_unsa/`)" + (f", con {ia['registros']} pruebas sobre registros preparadas sin IA" if ia.get('registros') else "") + ". El agente no lee la clave de la simulación |",
              f"| A.6.2.4 Verificación y validación | Verificador automático de citas, coherencia y cobertura: {n_obs} observaciones. La medición contra la clave se hace aparte (paso F) |",
              f"| A.6.2.8 Registro de eventos | {ia['llamadas']} llamadas al modelo; lo enviado y cada respuesta quedan en `llamadas/` y `metadatos.json` |",
              "| A.9.4 Uso previsto | El agente **propone**; el equipo auditor revisa y aprueba. No certifica ni reemplaza entrevistas ni pruebas en campo |",
              "| A.8.2 Información para los usuarios | Este apartado y el aviso de borrador al inicio del informe |",
              "| Datos personales (Ley N.° 29733; C8) | Solo documentos sintéticos; en la carga a la BD los nombres se cambian por cargos |", "",
              "La evaluación de impacto del propio agente (ISO/IEC 42001 A.5) es un documento aparte.", ""]
    l += [f"## {next(num)}. Aprobación", "", "| Rol | Nombre | Fecha |", "|---|---|---|", "| Auditor líder | | |", ""]
    (carpeta / "informe_auditoria.md").write_text("\n".join(l), encoding="utf-8")


def verificacion(carpeta: Path, observaciones: list[dict], citas: list[dict]) -> None:
    l = ["# Verificación automática del agente", "",
         "Comprobaciones de forma: no confirman que los resultados sean correctos.", "",
         f"**Observaciones:** {len(observaciones)}", ""]
    pasos = sorted({o["paso"] for o in observaciones})
    for p in pasos:
        l += [f"## {p}", ""] + [f"- [{o['regla']}] {o['detalle']}" for o in observaciones if o["paso"] == p] + [""]
    cats = {}
    for c in citas:
        cats[c["categoria"]] = cats.get(c["categoria"], 0) + 1
    l += ["## Citas de SK-02", "", ", ".join(f"{k}: {v}" for k, v in cats.items()) or "sin citas", ""]
    (carpeta / "verificacion.md").write_text("\n".join(l), encoding="utf-8")
