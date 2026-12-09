"""Seguimiento de los hallazgos de auditorías anteriores (ISO 19011:2026 6.7; ISO/IEC 27701:2025 10.2 d; C5).

1. El programa lee de la BD-PIMS-UNSA los hallazgos que esta auditoría debe verificar (abiertos o pendientes de
   verificación) con sus planes de acción.
2. Reglas sin IA, a la fecha de fin de la auditoría:
   - acción abierta con plazo posterior  -> [EN PLAZO]: no se cierra ni se reabre; se verifica en la siguiente;
   - acción abierta con plazo vencido    -> [NO EFICAZ]: la acción no se completó a tiempo; se reabre.
3. Si todas las acciones están cerradas, la eficacia se verifica con los documentos vigentes: SK-02 evalúa la fila
   «Verificación de HAL-…» (skill/sk02/seguimiento.md) y el verificador comprueba sus citas como en cualquier fila.
   Conforme o M -> [EFICAZ] · N u O -> [NO EFICAZ] (se reabre con esa clasificación) · Sin evidencia -> [NO EFICAZ].
"""

from agente.bd import BD

ESTANDAR = "Seguimiento ISO 19011 6.7"
PROCESO = "Seguimiento de hallazgos anteriores"


def preparar(bd: BD, plan: dict) -> list[dict]:
    """Hallazgos a verificar, cada uno con la regla aplicada (o None si lo evalúa SK-02)."""
    out = []
    for h in bd.pendientes_de_seguimiento(plan["codigo"], plan.get("inicio")):
        abiertas = [p for p in h["acciones"] if p["status"] in ("O", "P")]
        x = dict(h, accion=" / ".join(p["action_plan"] for p in h["acciones"]),
                 responsable=" / ".join(sorted({p["responsible"] for p in h["acciones"]})),
                 plazo=max(str(p["due_date"]) for p in h["acciones"]) if h["acciones"] else "—",
                 avance=min((p["progress"] or 0) for p in h["acciones"]) if h["acciones"] else 0,
                 cierre=max((str(p["closed_at"]) for p in h["acciones"] if p["closed_at"]), default=""),
                 regla=None, motivo="")
        if abiertas:
            p = min(abiertas, key=lambda p: str(p["due_date"]))
            if str(p["due_date"]) > plan["fin"]:
                x["regla"] = "EN PLAZO"
                x["motivo"] = (f"Acción al {p['progress']} %, plazo {p['due_date']} (posterior al cierre de la "
                               f"auditoría, {plan['fin']}); core_auditactionplan del {h['codigo']}.")
            else:
                x["regla"] = "NO EFICAZ"
                x["motivo"] = (f"Acción al {p['progress']} %, vencida el {p['due_date']} sin cerrar "
                               f"(core_auditactionplan del {h['codigo']}).")
        out.append(x)
    return out


def requisitos(pendientes: list[dict]) -> list[dict]:
    """Filas para SK-02 (solo los hallazgos con todas sus acciones cerradas)."""
    reqs = []
    for h in pendientes:
        if h["regla"]:
            continue
        reqs.append({
            "id": h["codigo"], "proceso": PROCESO, "accion": h["accion"],
            "requisito": f"Verificación de {h['codigo']} ({h['clasificacion']}, {h['auditoria']}, requisito "
                         f"{h['requisito']} de {h['edicion']}): {h['descripcion']}",
            "id_r": "Sí: la eficacia de la acción se demuestra con la información documentada vigente",
            "elementos": [
                {"codigo": "E1", "recomendacion": False,
                 "texto": f"La acción declarada como cerrada el {h['cierre'] or '—'} («{h['accion']}») está "
                          "implementada en la información documentada vigente"},
                {"codigo": "E2", "recomendacion": False,
                 "texto": "La situación que originó el hallazgo ya no se presenta en los documentos vigentes"}]})
    return reqs


def etiqueta(resultado: str) -> str:
    return "EFICAZ" if resultado in ("Conforme", "M") else "NO EFICAZ"


def consolidar(pendientes: list[dict], filas_sk02: list[dict]) -> list[dict]:
    """Une las reglas y las filas de SK-02 en una lista de verificaciones:
    {codigo, auditoria, clasificacion_original, requisito, edicion, descripcion, etiqueta, evidencia, origen,
     clasificacion_reapertura, fila}."""
    por_id = {f["id"]: f for f in filas_sk02}
    out = []
    for h in pendientes:
        base = {"codigo": h["codigo"], "auditoria": h["auditoria"], "clasificacion_original": h["clasificacion"],
                "requisito": h["requisito"], "edicion": h["edicion"], "descripcion": h["descripcion"],
                "accion": h["accion"], "responsable": h["responsable"], "plazo": h["plazo"]}
        if h["regla"]:
            reap = (h["clasificacion"] if h["clasificacion"] in ("N", "O") else "O") if h["regla"] == "NO EFICAZ" else ""
            out.append(dict(base, etiqueta=h["regla"], evidencia=h["motivo"], origen="regla del programa",
                            clasificacion_reapertura=reap,
                            fila={"requisito": f"Verificación de {h['codigo']}: {h['descripcion']}",
                                  "elementos_texto": f"E1 Falta: {h['motivo']}", "evidencia": h["motivo"],
                                  "hallazgo": f"La acción del {h['codigo']} no se completó en el plazo comprometido.",
                                  "elementos": []}))
            continue
        f = por_id.get(h["codigo"])
        if not f:
            out.append(dict(base, etiqueta="NO VERIFICADO", evidencia="SK-02 no devolvió la fila de seguimiento.",
                            origen="sin respuesta", clasificacion_reapertura="", fila=None))
            continue
        et = etiqueta(f["resultado"])
        reap = ""
        if et == "NO EFICAZ":
            reap = f["resultado"] if f["resultado"] in ("N", "O") else (
                h["clasificacion"] if h["clasificacion"] in ("N", "O") else "O")
        out.append(dict(base, etiqueta=et, evidencia=f["evidencia"], origen=f"SK-02 ({f['resultado']})",
                        clasificacion_reapertura=reap, fila=f))
    return out


def coherencia(verifs: list[dict], resultados: list[dict]) -> None:
    """Agente v0.7.1 (ISO 19011:2026 6.7): un seguimiento EFICAZ no es coherente si el mismo requisito (cláusulas
    4–10, cuya numeración no cambió entre ediciones) sale N u O en esta misma auditoría. Pasa a NO EFICAZ y se
    reabre con esa clasificación; el revisor confirma que el hallazgo nuevo trate el mismo problema."""
    por_id = {r["id"]: r for r in resultados}
    for v in verifs:
        r = por_id.get(v["requisito"])
        if v["etiqueta"] != "EFICAZ" or not r or r["resultado"] not in ("N", "O") or not v["requisito"][0].isdigit():
            continue
        v.update(etiqueta="NO EFICAZ", clasificacion_reapertura=r["resultado"],
                 origen=v["origen"] + f" + regla de coherencia: {v['requisito']} tiene resultado {r['resultado']} en esta auditoría",
                 evidencia=v["evidencia"] + f" Sin embargo, en esta auditoría el requisito {v['requisito']} resultó "
                                            f"{r['resultado']}: {r['evidencia']}")
