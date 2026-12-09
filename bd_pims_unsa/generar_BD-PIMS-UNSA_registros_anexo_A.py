"""Genera los registros del Anexo A de la BD-PIMS-UNSA (bloque 3 de formularios, 2026-12-09).

Entrada : bd_pims_unsa/registros_anexo_a_datos.py (fuente única, la misma de SIM-PIMS-21 a 28)
Salida  : bd_pims_unsa/BD-PIMS-UNSA_registros_anexo_A_PostgreSQL.sql
Tablas  : core_asset, core_personaldataimpactassessment, core_personaldataoperation, core_consent, core_consenthistory,
          core_arcorequest, core_arcohistory
Orden de carga: esquema → datos institucionales → simulación 2019–2026 → este archivo. Solo genera el archivo.

Uso: python bd_pims_unsa/generar_BD-PIMS-UNSA_registros_anexo_A.py
"""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import registros_anexo_a_datos as R  # noqa: E402

SALIDA = AQUI / "BD-PIMS-UNSA_registros_anexo_A_PostgreSQL.sql"
DUENO = {"Matrícula y registro académico": "Director de Servicios Académicos", "Admisión": "Directora de Admisión",
         "Bolsa de trabajo": "Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado",
         "Gestión de personal": "Jefe de la Unidad de Recursos Humanos",
         "Bienestar universitario": "Jefa de la Unidad de Salud y Psicopedagogía"}
CREA_CONS = {"ACT-INF-003": 18, "ACT-INF-005": 20, "ACT-INF-007": 21, "ACT-SRV-003": 18}


def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, (list, dict)):
        return "'" + json.dumps(v, ensure_ascii=False).replace("'", "''") + "'::jsonb"
    return "'" + str(v).replace("'", "''") + "'"


def ts(d, hora="09:00:00"):
    return None if d is None else f"{d} {hora}-05"


def coordinador(fecha):  # quién registra por la coordinación del PIMS (paso C)
    return 1 if fecha < "2022-07-01" else (2 if fecha < "2025-04-01" else 3)


def validar():
    errores = []
    codigos = [a["code"] for a in R.ACTIVOS]
    if len(set(codigos)) != len(codigos):
        errores.append("códigos de activo repetidos")
    for k in R.EIPD:
        if k not in codigos:
            errores.append(f"EIPD de un activo inexistente: {k}")
    for o in R.OPERACIONES:
        if o[2] not in codigos:
            errores.append(f"operación sobre un activo inexistente: {o[2]}")
    for c in R.CONSENTIMIENTOS + [{"fecha": a["recibido"]} for a in R.ARCO]:
        if c["fecha"] > R.CORTE:
            errores.append(f"registro posterior al corte: {c}")
    return errores


def sql():
    o = ["-- BD-PIMS-UNSA: registros del Anexo A (bloque 3). DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.",
         "-- Generado por generar_BD-PIMS-UNSA_registros_anexo_A.py — no editar a mano.", "\\set ON_ERROR_STOP on", "BEGIN;", ""]
    ins = lambda t, d: o.append(f"INSERT INTO pims_unsa.{t} ({', '.join(d)}) VALUES ({', '.join(q(v) for v in d.values())});")

    o.append("-- Activos de datos personales (uno por actividad del RAT, SIM-PIMS-28)")
    id_activo, id_eipd = {}, {}
    for n, a in enumerate(R.ACTIVOS, 1):
        id_activo[a["code"]] = n
        c, i, d = a["cid"]
        ins("core_asset", dict(
            id=n, created_at=ts(a["desde"]), updated_at=ts("2026-05-04"), is_deleted=False, deleted_at=None,
            code=a["code"], name=a["name"], description=f"Activo de datos personales de {a['rat']}", owner=a["owner"],
            custodians=a["cust"], location=a["loc"], is_data_asset=True, category=a["cat"], classification=a["clas"],
            usage_frequency=a["freq"], confidentiality=str(c), integrity=str(i), availability=str(d),
            weight_confidentiality=33.33, weight_integrity=33.33, weight_availability=33.34, purpose=a["purpose"],
            data_categories=a["cats"], role=dict(Responsable="R", Encargado="E")[a["role"]], pii_controls=["A.1.2.9", "A.1.4.8"], legal_basis=a["basis"],
            purpose_detail=a["purpose"], collection_origin=a["origin"], collection_procedure="Según el aviso de privacidad (SIM-PIMS-24)",
            data_usage=a["purpose"], retention_period=a["retention"], disposal_method=a["disposal"],
            third_party_transfer=bool(a["nat"] or a["intl"]), national_transfers=a["nat"], cross_border_flow=bool(a["intl"]),
            international_flows=a["intl"], times_compromised=0, processes_affected=None, loss_range=None, relevance=None,
            created_by_id=coordinador(a["desde"]), deleted_by_id=None, updated_by_id=3, process_id=R.PROC[a["proc"]],
            asset_value=round((c + i + d) / 3, 2), cid_method="S", legacy_code=a["rat"] if a["rat"].startswith("RAT") else None))
    o.append("")
    o.append("-- EIPD: una por activo (la crea el sistema al marcarlo como de datos personales)")
    for n, a in enumerate(R.ACTIVOS, 1):
        id_eipd[a["code"]] = n
        e = R.EIPD.get(a["code"], "no requiere")
        if e == "no requiere":
            e = dict(fecha="2025-06-16", resp="Jefa de la OPDP", nec=R.NO_REQUIERE, prop="", riesgos="Riesgo bajo para los titulares",
                     medidas="Controles generales del PIMS", aceptable=True, consulta=False, concl=R.NO_REQUIERE, prox="2028-06-16")
        vacia = e is None  # S-16
        ins("core_personaldataimpactassessment", dict(
            id=n, created_at=ts(a["desde"]), updated_at=ts(a["desde"] if vacia else e["fecha"]), is_deleted=False, deleted_at=None,
            assessment_date=None if vacia else e["fecha"], responsible=None if vacia else e["resp"],
            necessity_justification="" if vacia else e["nec"], proportionality_justification="" if vacia else e["prop"],
            data_subject_risks="" if vacia else e["riesgos"], mitigation_measures="" if vacia else e["medidas"],
            residual_risk_acceptable=None if vacia else e["aceptable"], prior_consultation_required=False if vacia else e["consulta"],
            conclusion="" if vacia else e["concl"], next_review_date=None if vacia else e["prox"], asset_id=n,
            created_by_id=coordinador(a["desde"]), deleted_by_id=None, updated_by_id=None if vacia else 3))
    o.append("")
    o.append("-- Transferencias y divulgaciones (SIM-PIMS-27)")
    for n, (f, tipo, act, dest, fin, base, resp, tf, pais, cats, desc, anula) in enumerate(R.OPERACIONES, 1):
        ins("core_personaldataoperation", dict(
            id=n, operation_type=tipo, occurred_at=ts(f), description=desc, recipient=dest, purpose=fin, legal_basis=base,
            responsible=resp, is_cross_border=tf, destination_country=pais or "", data_categories_involved=cats,
            annulment_reason=desc if anula else "", created_at=ts(f, "10:00:00"), annuls_id=anula,
            assessment_id=id_eipd[act], created_by_id=coordinador(f)))
    o.append("")
    o.append("-- Consentimientos (SIM-PIMS-21); S-15: cuatro de Bienestar 2026 sin evidencia")
    h = 0
    for n, c in enumerate(R.CONSENTIMIENTOS, 1):
        fin, cat, base, aviso = R._TRAT[c["activo"]]
        ins("core_consent", dict(
            id=n, created_at=ts(c["fecha"]), updated_at=ts(c["revocado"] or c["fecha"]), is_deleted=False, deleted_at=None,
            consent_code=c["code"], data_subject_id=c["subject"], data_subject_name=c["name"], email=c["email"], phone=None,
            purpose=fin, purpose_category=cat, legal_basis=base, privacy_notice_version=f"{aviso} v{'3.1' if aviso == 'AV-06' and c['fecha'] >= '2026-03-16' else ('3.0' if c['fecha'] >= '2025-06-16' else '2.0')}", capture_method=c["metodo"],
            granted_at=ts(c["fecha"]), expires_at=None, evidence_type=c["evidencia"],
            evidence_file=f"consentimientos/{c['code']}.pdf" if c["evidencia"] == "A" else None,
            evidence_file_name=f"{c['code']}.pdf" if c["evidencia"] == "A" else None,
            evidence_hash=R.huella(c["code"]) if c["evidencia"] else None,
            ip_address=f"10.20.0.{n}" if c["metodo"] == "W" else None,
            evidence_url=f"https://bolsa.unsa-simulada.example/consentimientos/{c['code']}" if c["evidencia"] == "U" else None,
            observations=c["obs"] or None, status=c["estado"], revoked_at=ts(c["revocado"]),
            revoked_reason="Retiro solicitado por el titular desde el portal" if c["revocado"] else None,
            created_by_id=CREA_CONS[c["activo"]], deleted_by_id=None, revoked_by_id=CREA_CONS[c["activo"]] if c["revocado"] else None,
            updated_by_id=None))
        h += 1
        ins("core_consenthistory", dict(id=h, status="O", changed_at=ts(c["fecha"]), actor="Titular", reason=None,
                                        capture_method=c["metodo"], note="Otorgado", changed_by_id=CREA_CONS[c["activo"]], consent_id=n))
        if c["revocado"]:
            h += 1
            ins("core_consenthistory", dict(id=h, status="R", changed_at=ts(c["revocado"]), actor="Titular",
                                            reason="Retiro solicitado por el titular", capture_method="W", note="Revocado",
                                            changed_by_id=CREA_CONS[c["activo"]], consent_id=n))
    o.append("")
    o.append("-- Solicitudes ARCO-P (SIM-PIMS-25); plazo interno de SIM-PIMS-10: 10 días hábiles")
    h = 0
    for a in R.ARCO:
        n = a["n"]
        ins("core_arcorequest", dict(
            id=n, created_at=ts(a["recibido"]), updated_at=ts(a["respuesta"] or a["recibido"]), is_deleted=False, deleted_at=None,
            case_code=a["code"], channel=a["canal"], applicant_first_names=f"Solicitante simulado {n:04d}",
            applicant_last_names="Simulado Simulado", applicant_doc_type="DNI", applicant_doc_number=f"9{n:07d}",
            applicant_address=None, applicant_district=None, applicant_province="Arequipa", applicant_department="Arequipa",
            applicant_phone=None, applicant_mobile=None, applicant_email=f"solicitante{n:04d}@unsa-simulada.example",
            applicant_portability_email=None, has_representative=False, rep_first_names=None, rep_last_names=None,
            rep_doc_type=None, rep_doc_number=None, rep_address=None, rep_district=None, rep_province=None, rep_department=None,
            rep_phone=None, rep_mobile=None, rep_email=None, right_type=a["derecho"], treatment=a["tratamiento"],
            description=f"Solicitud de {dict(A='acceso', R='rectificación', C='cancelación', O='oposición', P='portabilidad')[a['derecho']]}",
            responsible=DUENO[a["tratamiento"]], priority="M", status=a["estado"], reception_datetime=ts(a["recibido"]),
            sla_days=10, response_datetime=ts(a["respuesta"], "16:00:00"), response_notes=None if a["estado"] == "P" else a["nota"],
            created_by_id=2, deleted_by_id=None, updated_by_id=2))
        h += 1
        ins("core_arcohistory", dict(id=h, event_type="created", changed_at=ts(a["recibido"]), actor="Mesa de partes", new_status="R",
                                     note="Solicitud registrada", changed_by_id=2, request_id=n))
        h += 1
        ins("core_arcohistory", dict(id=h, event_type="status_changed", changed_at=ts(a["recibido"], "15:00:00"), actor="OPDP",
                                     new_status="P", note="Identidad verificada; derivada al dueño del proceso", changed_by_id=2, request_id=n))
        if a["respuesta"]:
            h += 1
            ins("core_arcohistory", dict(id=h, event_type="responded", changed_at=ts(a["respuesta"], "16:00:00"), actor=DUENO[a["tratamiento"]],
                                         new_status="A", note=a["nota"], changed_by_id=2, request_id=n))
    o.append("")
    for t in ("core_asset", "core_personaldataimpactassessment", "core_personaldataoperation", "core_consent",
              "core_consenthistory", "core_arcorequest", "core_arcohistory"):
        o.append(f"SELECT setval(pg_get_serial_sequence('pims_unsa.{t}', 'id'), (SELECT max(id) FROM pims_unsa.{t}));")
    o += ["COMMIT;", ""]
    return "\n".join(o)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    errores = validar()
    if errores:
        print("ERRORES:", *errores, sep="\n- ")
        return 1
    SALIDA.write_text(sql(), encoding="utf-8", newline="\n")
    print(f"{SALIDA.name}: {len(R.ACTIVOS)} activos, {len(R.ACTIVOS)} EIPD, {len(R.OPERACIONES)} operaciones, "
          f"{len(R.CONSENTIMIENTOS)} consentimientos, {len(R.ARCO)} solicitudes ARCO-P")
    return 0


if __name__ == "__main__":
    sys.exit(main())
