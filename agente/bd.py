"""Lector de la BD-PIMS-UNSA para el agente de auditoría (paso E).

Lee los volcados SQL de bd_pims_unsa/ (esquema, datos institucionales y simulación 2019–2026) sin necesidad de
PostgreSQL: interpreta las sentencias INSERT y los bloques COPY. Solo lectura: no escribe en ninguna base.

Reglas:
- Solo lee los archivos «BD-PIMS-UNSA_*_PostgreSQL.sql». Nunca lee simulacion/clave/ ni el módulo de datos de la
  simulación (simulacion_2019_2026_datos.py), que contiene los resultados esperados.
- El estado de un hallazgo no es una columna: se deriva con la convención C5
  (bd_pims_unsa/BD-PIMS-UNSA_Convenciones_de_registro_de_auditoria.md).
"""

import re
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIR_BD = RAIZ / "bd_pims_unsa"
ORDEN_ARCHIVOS = ("esquema_y_semillas", "datos_institucionales", "simulacion_2019-2026", "registros_anexo_A")

RE_INSERT = re.compile(r"INSERT INTO pims_unsa\.(\w+) \(([^)]*)\) VALUES \(")
RE_COPY = re.compile(r"^COPY pims_unsa\.(\w+) \(([^)]*)\) FROM stdin;$", re.M)
RE_HAL = re.compile(r"HAL-\d{4}-(?:\d{3}|E\d{2})")
RE_DESC = re.compile(r"^(HAL-\d{4}-(?:\d{3}|E\d{2}))(?: · reabre (HAL-\d{4}-(?:\d{3}|E\d{2})))? · \[([^|\]]+)\|\s*([^\]]+)\] · "
                     r"ítem (\d+) — (.*)$", re.S)
RE_ETIQUETA = re.compile(r"^\[([A-ZÁÉÍÓÚ ]+)\]")


# ---------------------------------------------------------------------------------------------------------------
# Interpretación del volcado SQL
# ---------------------------------------------------------------------------------------------------------------

def _valor(t: str):
    if t == "NULL":
        return None
    if t in ("true", "false"):
        return t == "true"
    if re.fullmatch(r"-?\d+", t):
        return int(t)
    if re.fullmatch(r"-?\d+\.\d+", t):
        return t  # numeric (p. ej., versión 3.10): se conserva como texto para no perder el cero final
    return t


def _valor_copy(v):
    """Valor de un bloque COPY: los booleanos van como t/f."""
    if v in ("t", "f"):
        return v == "t"
    return _valor(v) if v is not None and re.fullmatch(r"-?\d+", v) else v


def _valores(sql: str, i: int) -> tuple[list, int]:
    """Lee la lista de valores que empieza en sql[i] (justo después de «VALUES (»). Devuelve (valores, fin)."""
    vals, n = [], len(sql)
    while i < n:
        c = sql[i]
        if c in " \n\t,":
            i += 1
        elif c == ")":
            return vals, i + 1
        elif c == "'":
            j, partes = i + 1, []
            while True:
                k = sql.index("'", j)
                partes.append(sql[j:k])
                if k + 1 < n and sql[k + 1] == "'":
                    partes.append("'")
                    j = k + 2
                else:
                    i = k + 1
                    break
            vals.append("".join(partes))
            cast = re.match(r"::\w+(\[\])?", sql[i:])  # p. ej., '[...]'::jsonb: se conserva el texto
            if cast:
                i += cast.end()
        elif c == "(":  # subconsulta (p. ej., permisos): no se interpreta
            prof, j = 0, i
            while True:
                if sql[j] == "(":
                    prof += 1
                elif sql[j] == ")":
                    prof -= 1
                    if prof == 0:
                        break
                j += 1
            vals.append(None)
            i = j + 1
        else:
            m = re.match(r"[^,)\s]+", sql[i:])
            vals.append(_valor(m.group(0)))
            i += m.end()
    raise ValueError("lista de valores sin cerrar")


def _copy(bloque: str) -> list[list]:
    filas = []
    for linea in bloque.splitlines():
        if linea == r"\.":
            break
        filas.append([None if v == r"\N" else v.replace(r"\t", "\t").replace(r"\n", "\n").replace("\\\\", "\\")
                      for v in linea.split("\t")])
    return filas


def leer_sql(texto: str, tablas: dict[str, list[dict]]) -> None:
    for m in RE_INSERT.finditer(texto):
        cols = [c.strip().strip('"') for c in m.group(2).split(",")]
        vals, _ = _valores(texto, m.end())
        if len(vals) == len(cols):
            tablas.setdefault(m.group(1), []).append(dict(zip(cols, vals)))
    for m in RE_COPY.finditer(texto):
        cols = [c.strip().strip('"') for c in m.group(2).split(",")]
        for f in _copy(texto[m.end() + 1:]):
            if len(f) == len(cols):
                tablas.setdefault(m.group(1), []).append({c: _valor_copy(v) for c, v in zip(cols, f)})


# ---------------------------------------------------------------------------------------------------------------
# Consultas
# ---------------------------------------------------------------------------------------------------------------

def _version_num(v) -> tuple[int, int]:
    a, _, b = str(v).partition(".")
    return int(a), int((b or "0").ljust(2, "0"))


def version_corta(v) -> str:
    """'3.10' -> '3.1' · '1.00' -> '1.0' (C6)."""
    a, b = _version_num(v)
    return f"{a}.{b // 10}" if b % 10 == 0 else f"{a}.{b:02d}"


class BD:
    def __init__(self, carpeta: Path = DIR_BD):
        carpeta = Path(carpeta)
        if "clave" in {p.lower() for p in carpeta.resolve().parts}:
            raise ValueError("La carpeta indicada es la de la clave de la simulación: el agente no puede leerla.")
        self.archivos = []
        for parte in ORDEN_ARCHIVOS:
            self.archivos += sorted(carpeta.glob(f"BD-PIMS-UNSA_{parte}*_PostgreSQL.sql"))
        if not self.archivos:
            raise FileNotFoundError(f"No hay volcados BD-PIMS-UNSA_*_PostgreSQL.sql en {carpeta}")
        self.tablas: dict[str, list[dict]] = {}
        for a in self.archivos:
            leer_sql(a.read_text(encoding="utf-8"), self.tablas)

    def tabla(self, nombre: str) -> list[dict]:
        return [f for f in self.tablas.get(nombre, []) if not f.get("is_deleted")]

    # --- auditorías -----------------------------------------------------------------------------------------
    def auditorias(self) -> list[dict]:
        return sorted(self.tabla("core_audit"), key=lambda a: (a["start_date"], a["audit_code"]))

    def auditoria(self, codigo: str) -> dict | None:
        return next((a for a in self.tabla("core_audit") if a["audit_code"] == codigo), None)

    def items(self, audit_id: int) -> list[dict]:
        return sorted((i for i in self.tabla("core_auditchecklistitem") if i["audit_id"] == audit_id),
                      key=lambda i: i["position"])

    def hallazgos_de(self, audit_id: int) -> list[dict]:
        return sorted((h for h in self.tabla("core_auditfinding") if h["audit_id"] == audit_id),
                      key=lambda h: h["position"])

    def acciones(self, finding_id: int) -> list[dict]:
        return sorted((p for p in self.tabla("core_auditactionplan") if p["finding_id"] == finding_id),
                      key=lambda p: p["position"])

    def hallazgos(self, antes_de: str | None = None) -> list[dict]:
        """Hallazgos de las auditorías que terminaron antes de la fecha indicada, con su estado derivado (C5)
        a esa fecha. Cada uno: código, auditoría, clasificación, requisito, edición, descripción, evidencia,
        acciones, verificaciones posteriores, reabierto_por y estado."""
        auds = [a for a in self.auditorias() if antes_de is None or a["end_date"] < antes_de]
        por_id = {a["id"]: a for a in auds}
        lista, verifs, reaperturas = [], {}, {}
        for a in auds:
            for i in self.items(a["id"]):
                m = re.match(r"Verificación de (HAL-\S+?):", i["requirement"] or "")
                if m and i["standard"] == "Seguimiento ISO 19011 6.7":
                    et = RE_ETIQUETA.match(i["textual_evidence"] or "")
                    verifs.setdefault(m.group(1), []).append(
                        {"auditoria": a["audit_code"], "fecha": a["end_date"], "etiqueta": et.group(1) if et else "",
                         "evidencia": i["textual_evidence"]})
        for h in self.tabla("core_auditfinding"):
            a = por_id.get(h["audit_id"])
            if not a:
                continue
            m = RE_DESC.match(h["description"] or "")
            if not m:
                continue
            codigo, reabre, req, ed, item, texto = m.groups()
            if reabre:
                reaperturas[reabre] = codigo
            acc = self.acciones(h["id"])
            lista.append({"codigo": codigo, "reabre": reabre, "auditoria": a["audit_code"], "tipo": a["audit_type"],
                          "fin_auditoria": a["end_date"], "clasificacion": h["classification"],
                          "requisito": req.strip(), "edicion": ed.strip(), "descripcion": texto.strip(),
                          "evidencia": h["evidence"], "acciones": acc})
        for x in lista:
            x["verificaciones"] = verifs.get(x["codigo"], [])
            x["reabierto_por"] = reaperturas.get(x["codigo"])
            ult = x["verificaciones"][-1]["etiqueta"] if x["verificaciones"] else ""
            if x["reabierto_por"]:
                x["estado"] = "Reabierto"
            elif ult == "EFICAZ":
                x["estado"] = "Cerrado"
            elif any(p["status"] in ("O", "P") for p in x["acciones"]):
                x["estado"] = "Abierto"
            else:
                x["estado"] = "Pendiente de verificación"
        return sorted(lista, key=lambda x: (x["fin_auditoria"], x["codigo"]))

    def pendientes_de_seguimiento(self, codigo_auditoria: str, inicio: str | None = None) -> list[dict]:
        """Hallazgos que la auditoría indicada debe verificar (19011 6.7; C5 paso 1): los de auditorías anteriores
        que no están cerrados ni reabiertos."""
        a = self.auditoria(codigo_auditoria)
        corte = inicio or (a["start_date"] if a else date.today().isoformat())
        return [h for h in self.hallazgos(antes_de=corte) if h["estado"] in ("Abierto", "Pendiente de verificación")]

    # --- documentos -----------------------------------------------------------------------------------------
    def versiones(self, codigo_documento: str) -> list[dict]:
        doc = next((d for d in self.tabla("core_document") if d["code"] == codigo_documento), None)
        if not doc:
            return []
        vs = [dict(v, fecha=str(v["created_at"])[:10], corta=version_corta(v["version"]))
              for v in self.tabla("core_documentversion") if v["document_id"] == doc["id"]]
        return sorted(vs, key=lambda v: _version_num(v["version"]))

    def version_vigente(self, codigo_documento: str, fecha: str) -> dict | None:
        vs = [v for v in self.versiones(codigo_documento) if v["fecha"] <= fecha]
        return vs[-1] if vs else None

    # --- personas (C8) --------------------------------------------------------------------------------------
    def personas(self) -> dict[str, str]:
        """Nombre completo sintético -> cargo. Sirve para quitar nombres de los textos libres (C8)."""
        cargos = {p["user_id"]: p["position"] for p in self.tabla("core_userprofile")}
        return {f"{u['first_name']} {u['last_name']}".strip(): cargos.get(u["id"], "personal de la UNSA")
                for u in self.tabla("auth_user") if u.get("first_name")}

    # --- insumos de otros agentes ---------------------------------------------------------------------------
    def periodo_de_riesgos(self, fecha: str) -> dict | None:
        ps = [p for p in self.tabla("core_riskperiod") if str(p["start_date"]) <= fecha]
        return max(ps, key=lambda p: p["start_date"]) if ps else None

    def riesgos(self, fecha: str) -> list[dict]:
        p = self.periodo_de_riesgos(fecha)
        return [r for r in self.tabla("core_riskevaluation") if p and r["period_id"] == p["id"]]

    def incidentes(self, desde: str, hasta: str) -> list[dict]:
        return [i for i in self.tabla("core_incident") if desde <= str(i["incident_date"])[:10] <= hasta]

    def procesos(self) -> list[dict]:
        return sorted(self.tabla("core_process"), key=lambda p: p["code"])


def anonimizar(texto: str, personas: dict[str, str]) -> str:
    """Reemplaza los nombres sintéticos por el cargo (C8: en los textos libres solo van cargos y unidades)."""
    for nombre in sorted(personas, key=len, reverse=True):
        cargo = personas[nombre]

        def cambio(m, cargo=cargo):
            # «Nombre, Jefa de la OPDP» -> «Jefa de la OPDP» (el cargo ya está escrito a continuación)
            if m.group(1) and m.string[m.end():].lower().startswith(cargo.split(" (")[0][:10].lower()):
                return ""
            return cargo + (m.group(1) or "")
        texto = re.sub(r"(?:(?:Ing|Dra?|Mg|Lic|Abog|CPC)\.\s+)?" + re.escape(nombre) + r"(,\s*)?", cambio, texto)
    return texto
