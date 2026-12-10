"""Herramientas de datos del asistente del auditor (v0.6). Sin IA: todo sale de la BD-PIMS-UNSA y de los archivos
de una ejecución del agente. El modelo nunca decide a quién se escribe ni en qué grupo queda cada persona.

- resolver(): cargo registrado (con el nombre de su año, convención C1) -> usuario activo hoy, con el motivo.
- implicados(): responsables de los hallazgos y del seguimiento, agrupados por regla (G1–G4).
- planes_por_vencer(), sin_evidencia(), dudosos_de(): insumos de los demás casos.
- clasificar_necesidad(): a dónde se deriva lo que responde un implicado (ACC o CAP).
"""

import csv
import json
import re
import unicodedata
from datetime import date, timedelta
from difflib import SequenceMatcher
from pathlib import Path

from agente.bd import BD, anonimizar
from agente.programa import PALABRAS

RE_HAL = re.compile(r"HAL-\d{4}-(?:\d{3}|E\d{2})")
DIR_DOCS = Path(__file__).resolve().parent.parent / "simulacion" / "documentos"
# Respaldo si no está SIM-PIMS-15 (conformación del comité, FOR-PIMS-12)
COMITE_RESPALDO = [("Presidente", "Director General de Administración"), ("Secretaria técnica", "Jefa de la OPDP"),
                   ("Miembro", "Jefe de la OTI"), ("Miembro", "Jefa de la Oficina de Asesoría Jurídica")]


def leer_registro_auditores(carpeta: Path = DIR_DOCS) -> tuple[list[dict], str]:
    """Auditores internos de la versión vigente de SIM-PIMS-18 (FOR-PIMS-10-A6): código, cargo, persona, unidad, rol,
    formación y estado. Lista vacía si el registro no existe."""
    doc = next(iter(sorted(carpeta.glob("SIM-PIMS-18_*.md"))), None) if carpeta.exists() else None
    if not doc:
        return [], "sin registro (SIM-PIMS-18)"
    out = []
    for linea in doc.read_text(encoding="utf-8").splitlines():
        c = [x.strip() for x in linea.strip().strip("|").split("|")]
        if len(c) == 9 and re.match(r"AUD-INT-\d+", c[0]):
            cargo, _, persona = c[1].partition(" · ")
            out.append({"codigo": c[0], "cargo": cargo, "persona": persona.replace("(persona simulada)", "").strip(),
                        "unidad": c[2], "rol": c[3], "formacion": c[4], "experiencia": c[5],
                        "activo": c[8].startswith("Activo")})
    version = re.search(r"_v([\d.]+)_", doc.name)
    return out, f"SIM-PIMS-18 v{version.group(1) if version else '?'}"


def leer_comite(carpeta: Path = DIR_DOCS) -> tuple[list[tuple[str, str]], str]:
    """(rol, cargo) del comité según la versión vigente de SIM-PIMS-15 (tabla «Conformación»), y la fuente.
    Las filas sin titular fijo («Según designación anual») se omiten: no hay a quién escribir sin adivinar."""
    doc = next(iter(sorted(carpeta.glob("SIM-PIMS-15_*.md"))), None) if carpeta.exists() else None
    if not doc:
        return COMITE_RESPALDO, "respaldo (sin SIM-PIMS-15)"
    filas = []
    for linea in doc.read_text(encoding="utf-8").splitlines():
        celdas = [x.strip() for x in linea.strip().strip("|").split("|")]
        if len(celdas) == 5 and re.match(r"(Presidente|Secretari|Miembro)", celdas[0]) and \
                "designación anual" not in celdas[3]:
            filas.append((celdas[0], celdas[1]))
    version = re.search(r"_v([\d.]+)_", doc.name)
    return (filas or COMITE_RESPALDO), f"SIM-PIMS-15 v{version.group(1) if version else '?'}"

# Grupos de la citación (regla en código; plan_asistente_auditor.md §4)
GRUPOS = {
    "G1": "advertencia",   # N, o seguimiento NO EFICAZ (se reabre)
    "G2": "atencion",      # O / M, o acción EN PLAZO
    "G3": "felicitacion",  # seguimiento EFICAZ
    "G4": "informativo",   # convocado sin hallazgos propios
}
NOMBRE_GRUPO = {"G1": "Advertencia", "G2": "Atención", "G3": "Felicitación", "G4": "Informativo"}
GRUPO_POR_NOMBRE = {v: k for k, v in GRUPOS.items()}

# Nombres de unidades y cargos 2019–2021 -> desde 2022 (BD-PIMS-UNSA_Modelo_institucional_y_CAP_sintetico.md §3–4).
# Se aplican sobre el texto canónico (minúsculas, sin tildes, masculino genérico, sin paréntesis).
EQUIVALENCIAS = [
    ("oficina universitario de informatica y sistemas", "oti"),
    ("ouis", "oti"),
    ("oficina universitario de calidad", "oficina de gestion de la calidad"),
    ("oficina universitario de asesoria legal", "oficina de asesoria juridica"),
    ("oficina universitario de planeamiento", "oficina de planeamiento presupuesto y modernizacion"),
    ("subdirector de bienestar universitario", "jefe de la unidad de salud y psicopedagogia"),
    ("director universitario de desarrollo estudiantil",
     "jefe de la unidad de desarrollo estudiantil del egresado y graduado"),
    ("subdirector de recursos humanos", "jefe de la unidad de recursos humanos"),
    ("director universitario de admision", "director de admision"),
    ("director universitario de gestion de la investigacion", "director de investigacion"),
    ("responsable de tramite documentario", "jefe de la unidad de tramite documentario y atencion al usuario"),
    ("oficial de datos personales por encargo", "jefe de la opdp"),
]
FEMENINOS = {"jefa": "jefe", "directora": "director", "rectora": "rector", "vicerrectora": "vicerrector",
             "subdirectora": "subdirector", "auditora": "auditor", "universitaria": "universitario"}
CABEZA = re.compile(r"^(jefe|director|rector|secretario general)\b")


def canon(texto: str) -> str:
    t = unicodedata.normalize("NFKD", (texto or "").lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"\([^)]*\)", " ", t)
    t = re.sub(r"[^a-z0-9 ]", " ", t)
    return " ".join(FEMENINOS.get(w, w) for w in t.split())


def _leer_csv(ruta: Path) -> list[dict]:
    if not ruta.exists():
        return []
    with ruta.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def _corto(texto: str, n: int = 160) -> str:
    t = " ".join((texto or "").split())
    return t if len(t) <= n else t[: n - 1].rsplit(" ", 1)[0] + "…"


class Contexto:
    """Una ejecución del agente + la BD. Es lo único que consultan las herramientas."""

    def __init__(self, carpeta: Path, bd: BD | None = None, asignaciones: dict[str, int] | None = None):
        """`asignaciones`: {cargo registrado: user_id} que el auditor decide cuando el programa no pudo resolverlo."""
        self.carpeta = Path(carpeta)
        self.asignaciones = dict(asignaciones or {})
        meta = json.loads((self.carpeta / "metadatos.json").read_text(encoding="utf-8"))
        self.plan = meta["plan"] if isinstance(meta.get("plan"), dict) else {}
        self.auditoria = self.plan.get("codigo", "AUD-¿?")
        self.bd = bd or BD()
        self.hallazgos = _leer_csv(self.carpeta / "hallazgos.csv")
        self.planes = _leer_csv(self.carpeta / "plan_accion.csv")
        self.seguimiento = _leer_csv(self.carpeta / "seguimiento.csv")
        self.lista = _leer_csv(self.carpeta / "lista_verificacion.csv")
        self.revision = {r["N.°"]: r for r in _leer_csv(self.carpeta / "revision_equipo.csv")}
        perfiles = {p["user_id"]: p for p in self.bd.tabla("core_userprofile")}
        self.usuarios = [dict(u, cargo=perfiles[u["id"]]["position"], area=perfiles[u["id"]]["area"],
                              nombre=f"{u['first_name']} {u['last_name']}".strip())
                         for u in self.bd.tabla("auth_user") if u["id"] in perfiles]
        self.activos = [u for u in self.usuarios if u["is_active"]]
        self._cache: dict[str, dict | None] = {}
        self.comite, self.fuente_comite = leer_comite()

    # ---------- personas ----------
    def nombres(self) -> list[str]:
        """Nombres y apellidos de todas las personas (para comprobar que el modelo no los escriba)."""
        out = set()
        for u in self.usuarios:
            out.add(u["nombre"])
            out.update(p for p in u["last_name"].split() if len(p) > 3 and p not in ("Simulado", "Simulada",
                                                                                     "Ficticio", "Ficticia"))
        return sorted(out)

    def resolver(self, cargo: str) -> dict | None:
        """Cargo o unidad registrados -> usuario activo hoy. None si no se puede resolver sin adivinar."""
        if cargo in self._cache:
            return self._cache[cargo]
        r = self._resolver(cargo)
        self._cache[cargo] = r
        return r

    def _persona(self, u: dict, cargo: str, motivo: str) -> dict:
        return {"user_id": u["id"], "nombre": u["nombre"], "cargo": u["cargo"], "correo": u["email"],
                "cargo_registrado": cargo, "motivo": motivo}

    def _resolver(self, cargo: str) -> dict | None:
        if cargo in self.asignaciones:
            u = next((u for u in self.activos if u["id"] == self.asignaciones[cargo]), None)
            return self._persona(u, cargo, "asignado por el auditor") if u else None
        bruto = (cargo or "").lower()
        c = canon(cargo)
        if not c:
            return None
        objetivo, motivo = c, "mismo cargo"
        rol_comite = self._rol_comite(c)
        if rol_comite:
            objetivo, motivo = canon(rol_comite[1]), f"{rol_comite[0].lower()} del comité ({self.fuente_comite})"
        elif "coordinador del pims" in bruto:
            objetivo, motivo = "jefe de la opdp", "rol de coordinador del PIMS: lo ejerce la OPDP desde 2025-04"
        else:
            for viejo, nuevo in EQUIVALENCIAS:
                if viejo in objetivo:
                    objetivo = objetivo.replace(viejo, nuevo)
                    motivo = f"cargo equivalente vigente («{cargo}» → organigrama 2022 / OPDP 2025)"
        exactos = [u for u in self.activos if canon(u["cargo"]) == objetivo]
        if len(exactos) == 1:
            return self._persona(exactos[0], cargo, motivo)
        # Unidad en lugar de cargo (p. ej., «Oficina de Asesoría Jurídica», «Rectorado»): su titular
        jefes = [u for u in self.activos if canon(u["area"]) == objetivo and CABEZA.match(canon(u["cargo"]))]
        if len(jefes) == 1:
            return self._persona(jefes[0], cargo, "titular de la unidad registrada")
        # Cargo genérico «Rector» -> quien ocupa hoy el cargo (la gestión cambió en 2021-07)
        parecidos = sorted(((SequenceMatcher(None, objetivo, canon(u["cargo"])).ratio(), u) for u in self.activos),
                           key=lambda x: -x[0])
        if parecidos and parecidos[0][0] >= 0.9 and (len(parecidos) == 1 or parecidos[1][0] < 0.9):
            return self._persona(parecidos[0][1], cargo, "coincidencia aproximada del cargo")
        return None

    def responsables(self, cargo: str) -> list[dict]:
        """Como resolver(), pero un colectivo («Dueños de proceso») se expande a los dueños de los procesos del alcance
        de la auditoría (core_process + plan), cada uno con su propio correo."""
        if canon(cargo).startswith("duenos de proceso") and cargo not in self.asignaciones:
            out = {}
            for pr in self.procesos_en_alcance():
                r = self.resolver(pr["responsible"])
                if r:
                    out.setdefault(r["user_id"], dict(r, cargo_registrado=cargo,
                                                      motivo=f"dueño de {pr['code']} (hallazgo dirigido a los dueños de proceso)"))
            return list(out.values())
        r = self.resolver(cargo)
        return [r] if r else []

    def _rol_comite(self, c: str) -> tuple[str, str] | None:
        """«Secretaría del CPSI», «secretario técnico del comité», «presidente del CSI» → (rol, cargo) de SIM-PIMS-15."""
        if not re.search(r"\b(cpsi|csi|comite)\b", c):
            return None
        for clave in ("secretari", "presiden"):
            if clave in c:
                return next(((r, cg) for r, cg in self.comite if canon(r).startswith(clave)), None)
        return None

    # ---------- hallazgos e implicados ----------
    def _clasificacion_revisada(self, h: dict) -> str | None:
        """Aplica la revisión del equipo: «Descartado» excluye; «Reclasificado a X» cambia la clasificación."""
        rev = (self.revision.get(h["N.°"], {}).get("Revisión del equipo") or h.get("Revisión del auditor") or "")
        if rev == "Descartado":
            return None
        m = re.match(r"Reclasificado a ([NOM])", rev)
        return m.group(1) if m else h["Clasificación"]

    def items(self) -> list[dict]:
        """Hallazgos de la ejecución (con su responsable del plan de acción) y verificaciones de seguimiento."""
        resp = {p["Hallazgo"]: p for p in self.planes}
        out = []
        for s in self.seguimiento:
            res = s["Resultado"].strip("[]")
            grupo = {"NO EFICAZ": "G1", "EN PLAZO": "G2", "EFICAZ": "G3"}.get(res, "G2")
            out.append({"codigo": s["Hallazgo"], "tipo": "seguimiento", "estado": res, "grupo": grupo,
                        "responsable": s["Responsable"], "requisito": s["Requisito (edición)"],
                        "resumen": _corto(s["Acción comprometida"], 140), "plazo": s["Plazo"],
                        "reapertura": s["Reapertura"] if s["Reapertura"] not in ("", "—") else ""})
        for h in self.hallazgos:
            clas = self._clasificacion_revisada(h)
            if not clas:
                continue
            p = resp.get(h["N.°"], {})
            out.append({"codigo": h["N.°"], "tipo": "hallazgo", "estado": clas,
                        "grupo": "G1" if clas == "N" else "G2", "responsable": p.get("Responsable", ""),
                        "requisito": h["Requisitos"], "resumen": _corto(h["Descripción"]),
                        "plazo": p.get("Fecha compromiso", ""),
                        "reapertura": h["Reabre"] if h.get("Reabre") not in (None, "", "—") else ""})
        return out

    def implicados(self, grupos: list[str] | None = None, incluir_cargos: list[str] | None = None) -> dict:
        """Una entrada por persona con todos sus ítems y el grupo más grave. Lo que no se resuelve va aparte."""
        personas, sin_resolver = {}, []
        for it in self.items():
            todos = self.responsables(it["responsable"])
            if not todos:
                sin_resolver.append(it)
                continue
            for p in todos:
                e = personas.setdefault(p["user_id"], dict(p, items=[], cargos_registrados=set()))
                e["items"].append(it)
                e["cargos_registrados"].add(it["responsable"])
        for cargo in incluir_cargos or []:
            p = self.resolver(cargo)
            if not p:
                sin_resolver.append({"codigo": "—", "tipo": "convocado", "responsable": cargo, "estado": "",
                                     "grupo": "G4", "requisito": "", "resumen": "Convocado por el auditor",
                                     "plazo": "", "reapertura": ""})
            elif p["user_id"] not in personas:
                personas[p["user_id"]] = dict(p, items=[], cargos_registrados={cargo})
        out = []
        for e in personas.values():
            e["grupo"] = min((i["grupo"] for i in e["items"]), default="G4")
            e["cargos_registrados"] = sorted(e["cargos_registrados"])
            e["codigos"] = [i["codigo"] for i in e["items"]]
            out.append(e)
        if grupos:
            claves = {GRUPO_POR_NOMBRE.get(g, g) for g in grupos}
            out = [e for e in out if e["grupo"] in claves]
        orden = {"G1": 0, "G2": 1, "G3": 2, "G4": 3}
        return {"personas": sorted(out, key=lambda e: (orden[e["grupo"]], e["cargo"])), "sin_resolver": sin_resolver}

    # ---------- planes de acción ----------
    def planes_abiertos(self) -> list[dict]:
        """Acciones abiertas de auditorías anteriores (BD) y las propuestas en esta ejecución.
        De la BD solo cuentan los hallazgos que esta auditoría verificó y no reabrió: las acciones de hallazgos
        reabiertos quedan reemplazadas por el plan del hallazgo nuevo, y las más antiguas ya se cerraron por C5."""
        vigentes = {s["Hallazgo"] for s in self.seguimiento if s["Reapertura"] in ("", "—")}
        codigos = {}
        for f in self.bd.tabla("core_auditfinding"):
            m = RE_HAL.search(f["description"] or "")
            if m:
                codigos[f["id"]] = m.group(0)
        out = [{"codigo": codigos[p["finding_id"]], "accion": p["action_plan"],
                "responsable": p["responsible"], "plazo": str(p["due_date"]), "avance": p["progress"] or 0,
                "origen": "BD-PIMS-UNSA"}
               for p in self.bd.tabla("core_auditactionplan")
               if p["status"] in ("O", "P") and codigos.get(p["finding_id"]) in vigentes]
        out += [{"codigo": p["Hallazgo"], "accion": p["Acción correctiva"], "responsable": p["Responsable"],
                 "plazo": p["Fecha compromiso"], "avance": int(p.get("Avance") or 0),
                 "origen": f"propuesta {self.auditoria}"}
                for p in self.planes if p.get("Estado", "O") in ("O", "P")]
        return out

    def planes_por_vencer(self, hoy: date, dias: int) -> dict:
        limite = (hoy + timedelta(days=dias)).isoformat()
        personas, sin_resolver = {}, []
        for p in self.planes_abiertos():
            if not p["plazo"] or p["plazo"] > limite:
                continue
            p = dict(p, vencida=p["plazo"] < hoy.isoformat(),
                     dias=(date.fromisoformat(p["plazo"]) - hoy).days, resumen=_corto(p["accion"], 140))
            todos = self.responsables(p["responsable"])
            if not todos:
                sin_resolver.append(p)
                continue
            for r in todos:
                personas.setdefault(r["user_id"], dict(r, items=[]))["items"].append(p)
        for e in personas.values():
            e["items"].sort(key=lambda i: i["plazo"])
            e["codigos"] = [i["codigo"] for i in e["items"]]
        return {"personas": list(personas.values()), "sin_resolver": sin_resolver, "limite": limite}

    # ---------- evidencia ----------
    def responsable_de_requisito(self, fila: dict) -> tuple[str, str]:
        """(cargo, motivo): dueño del proceso al que apunta el requisito; si no hay, el coordinador del PIMS."""
        texto = f"{fila.get('Requisito', '')} {fila.get('Evidencia encontrada', '')}".lower()
        procesos = {p["code"]: p for p in self.bd.procesos()}
        for codigo, rx in PALABRAS:
            if re.search(rx, texto) and codigo in procesos:
                return procesos[codigo]["responsible"], f"dueño de {codigo} {procesos[codigo]['name']}"
        return procesos["PR-E01"]["responsible"], "coordinador del PIMS (requisito transversal)"

    def sin_evidencia(self, requisitos: list[str] | None = None) -> dict:
        personas, sin_resolver = {}, []
        for f in self.lista:
            if f["Resultado propuesto"] != "Sin evidencia":
                continue
            if requisitos and f["Código de requisito"] not in requisitos:
                continue
            cargo, motivo = self.responsable_de_requisito(f)
            it = {"codigo": f["Código de requisito"], "resumen": _corto(f["Requisito"], 140), "motivo": motivo,
                  "responsable": cargo}
            r = self.resolver(cargo)
            if not r:
                sin_resolver.append(it)
                continue
            personas.setdefault(r["user_id"], dict(r, items=[]))["items"].append(it)
        for e in personas.values():
            e["codigos"] = [i["codigo"] for i in e["items"]]
        return {"personas": list(personas.values()), "sin_resolver": sin_resolver}

    def dudosos_de(self, user_id: int, maximo: int = 4) -> list[dict]:
        """Requisitos con alerta del verificador cuyo dueño es esta persona (para preparar la entrevista)."""
        out = []
        for f in self.lista:
            if not f.get("Alerta del verificador"):
                continue
            cargo, _ = self.responsable_de_requisito(f)
            r = self.resolver(cargo)
            if r and r["user_id"] == user_id:
                out.append({"codigo": f["Código de requisito"], "resumen": _corto(f["Requisito"], 120),
                            "resultado": f["Resultado propuesto"], "alerta": _corto(f["Alerta del verificador"], 120)})
        return out[:maximo]

    # ---------- reuniones de apertura y cierre (ISO 19011:2026 6.4.3 y 6.4.10) ----------
    @property
    def CPSI(self) -> list[str]:
        """Integrantes del comité con titular fijo (SIM-PIMS-15 vigente)."""
        return [cargo for _, cargo in self.comite]

    def procesos_en_alcance(self) -> list[dict]:
        """Procesos que nombra el alcance del plan (mismas palabras clave que el programa plurianual)."""
        texto = (self.plan.get("alcance") or "").lower()
        procesos = {p["code"]: p for p in self.bd.procesos()}
        codigos = [c for c, rx in PALABRAS if re.search(rx, texto) and c in procesos]
        if re.search(r"\bpersonal\b", texto) and "PR-S01" in procesos and "PR-S01" not in codigos:
            codigos.append("PR-S01")
        return [procesos[c] for c in codigos]

    def convocados_reunion(self, tipo: str, incluir_cargos: list[str] | None = None) -> dict:
        """Apertura: dirección del auditado (CPSI) y dueños de los procesos del alcance. Cierre: además la alta
        dirección y todos los responsables de hallazgos (19011 6.4.10)."""
        motivos: dict[str, tuple[str, str]] = {}
        for c in self.CPSI:
            motivos.setdefault(c, (c, "integrante del CPSI (dirección del auditado)"))
        for p in self.procesos_en_alcance():
            motivos.setdefault(p["responsible"], (p["responsible"], f"dueño de {p['code']} {p['name']}"))
        if tipo == "cierre":
            motivos.setdefault("Rector", ("Rector", "alta dirección (19011 6.4.10)"))
            for it in self.items():
                if canon(it["responsable"]).startswith("duenos de proceso"):
                    continue  # colectivo: ya están convocados como dueños de los procesos del alcance
                motivos.setdefault(it["responsable"], (it["responsable"], "responsable de hallazgos"))
        for c in incluir_cargos or []:
            motivos.setdefault(c, (c, "convocado por el auditor"))
        personas, sin_resolver = {}, []
        for cargo, motivo in motivos.values():
            r = self.resolver(cargo)
            if not r:
                sin_resolver.append({"codigo": "—", "responsable": cargo, "estado": motivo})
                continue
            e = personas.setdefault(r["user_id"], dict(r, items=[], codigos=[], motivos=[]))
            if motivo not in e["motivos"]:
                e["motivos"].append(motivo)
        return {"personas": sorted(personas.values(), key=lambda e: e["cargo"]), "sin_resolver": sin_resolver}

    def resultados(self) -> dict:
        """Cifras de la auditoría para el cierre y el resumen a la dirección (propuestas, con la revisión aplicada)."""
        from collections import Counter
        lista = Counter(f["Resultado propuesto"] for f in self.lista)
        hall = [dict(h, clas=self._clasificacion_revisada(h)) for h in self.hallazgos]
        hall = [h for h in hall if h["clas"]]
        resp = {p["Hallazgo"]: p for p in self.planes}
        return {"requisitos": len(self.lista), "lista": dict(lista), "hallazgos": hall,
                "por_clase": dict(Counter(h["clas"] for h in hall)),
                "seguimiento": [{"codigo": s["Hallazgo"], "resultado": s["Resultado"].strip("[]"),
                                 "reapertura": s["Reapertura"]} for s in self.seguimiento],
                "planes": resp, "revisado": bool(self.revision)}

    def no_conformidades(self, incluir_observaciones: bool = False) -> list[dict]:
        clases = ("N", "O") if incluir_observaciones else ("N",)
        resp = {p["Hallazgo"]: p for p in self.planes}
        out = []
        for h in self.hallazgos:
            clas = self._clasificacion_revisada(h)
            if clas not in clases:
                continue
            p = resp.get(h["N.°"], {})
            todos = self.responsables(p.get("Responsable", ""))
            out.append({"Hallazgo": h["N.°"], "Clasificación": clas,
                        "Reabre": h.get("Reabre") if h.get("Reabre") not in (None, "", "—") else "",
                        "Requisito": h["Requisitos"], "Descripción": h["Descripción"],
                        "Responsable registrado": p.get("Responsable", ""),
                        "Responsable hoy": "; ".join(r["cargo"] for r in todos) or "SIN RESOLVER",
                        "Corrección inmediata": p.get("Corrección inmediata", ""),
                        "Acción correctiva propuesta": p.get("Acción correctiva", ""),
                        "Fecha compromiso": p.get("Fecha compromiso", ""),
                        "Verificación de eficacia": p.get("Verificación de eficacia", ""),
                        "Estado": "pendiente de registro en el registro único de no conformidades (SIM-PIMS-14)"})
        return out

    def dueno_registro_nc(self) -> str:
        """Cargo responsable del registro único de no conformidades (core_document SIM-PIMS-14)."""
        d = next((d for d in self.bd.tabla("core_document") if d["code"] == "SIM-PIMS-14"), None)
        return d["responsible"] if d else "Jefa de la OPDP"

    # ---------- equipo auditor (ISO 19011:2026 cl. 7; ISO/IEC 27701:2025 9.2) ----------
    def equipo_auditor(self) -> list[dict]:
        """Integrantes de la auditoría (core_audit), con su unidad y sus capacitaciones registradas."""
        a = self.bd.auditoria(self.auditoria) or {}
        texto = "; ".join(x for x in (a.get("lead_auditor"), a.get("audit_team")) if x)
        capac = {t["id"]: t for t in self.bd.tabla("core_training")}
        out = []
        for k, parte in enumerate(p.strip() for p in texto.split(";") if p.strip()):
            u = next((u for u in self.usuarios if parte.startswith(u["nombre"])), None)
            if not u:
                continue
            cursos = [capac[x["training_id"]] for x in self.bd.tabla("core_trainingassignment")
                      if x["user_id"] == u["id"] and x["passed"]]
            out.append({"rol": "Auditor(a) líder" if k == 0 else "Auditor(a)", "cargo": u["cargo"], "area": u["area"],
                        "user_id": u["id"], "capacitaciones": [f"{c['training_code']} {c['title']}" for c in cursos]})
        return out

    def areas_auditadas(self) -> list[str]:
        a = self.bd.auditoria(self.auditoria) or {}
        return [x.strip() for x in (a.get("involved_areas") or "").split(";") if x.strip()]

    # ---------- respuestas recibidas ----------
    def persona_por_correo(self, correo: str) -> dict | None:
        u = next((u for u in self.usuarios if u["email"].lower() == (correo or "").lower()), None)
        return self._persona(u, u["cargo"], "remitente de la respuesta") if u else None

    # ---------- consultas ----------
    def bloque_consulta(self, hoy: date) -> str:
        imp = self.implicados()
        def desc(i):
            if i["tipo"] == "seguimiento":
                return (f"{i['codigo']} seguimiento de un hallazgo anterior: resultado {i['estado']}"
                        + (f", reabierto como {i['reapertura']}" if i["reapertura"] else ""))
            return f"{i['codigo']} hallazgo {i['estado']} req. {i['requisito']}"

        l = [f"<<<DATOS DE LA AUDITORÍA {self.auditoria} (fecha de hoy: {hoy.isoformat()})>>>",
             "Implicados (cargo | grupo | ítems):"]
        for e in imp["personas"]:
            l.append(f"- {e['cargo']} | {NOMBRE_GRUPO[e['grupo']]} | " + "; ".join(desc(i) for i in e["items"]))
        for it in imp["sin_resolver"]:
            l.append(f"- (responsable sin resolver: {it['responsable']}) | {it['codigo']} {it['estado']}")
        if self.bd is not None:  # programa de auditorías registrado (core_audit); sin nombres de personas
            auds = self.bd.auditorias()
            n_hal = {}
            for f in self.bd.tabla("core_auditfinding"):
                n_hal[f["audit_id"]] = n_hal.get(f["audit_id"], 0) + 1
            estado_a = {"P": "planificada", "R": "en curso", "C": "cerrada"}
            l.append(f"Auditorías registradas en la BD-PIMS-UNSA (core_audit): {len(auds)} en total, "
                     f"{sum(a['audit_type'] == 'I' for a in auds)} internas y {sum(a['audit_type'] == 'E' for a in auds)} "
                     f"externas; la auditoría seleccionada en la aplicación es {self.auditoria}. "
                     "Código | tipo | fechas | estado | hallazgos registrados | alcance:")
            l += [f"- {a['audit_code']} | {'interna' if a['audit_type'] == 'I' else 'externa'} | {a['start_date']} a "
                  f"{a['end_date']} | {estado_a.get(a['status'], a['status'])} | {n_hal.get(a['id'], 0)} | "
                  f"{_corto(a['scope'] or '', 110)}" for a in auds]
        l.append("Planes de acción ABIERTOS (los únicos que pueden estar vencidos; los demás ya se cerraron o se "
                 "reemplazaron por el plan de un hallazgo reabierto) — código | responsable | plazo | estado | avance | "
                 "origen | acción. Origen «BD-PIMS-UNSA» = plan de una auditoría anterior registrado en "
                 "core_auditactionplan: su responsable y su plazo están confirmados. Origen «propuesta …» = plan "
                 "propuesto por el agente en esta ejecución: responsable y plazo son propuestas, aún sin confirmar por el "
                 "equipo auditor ni por el área.")
        l += [f"- {p['codigo']} | {p['responsable']} | {p['plazo']} | "
              f"{'VENCIDO' if p['plazo'] < hoy.isoformat() else 'en plazo'} | {p['avance']} % | "
              f"{'BD-PIMS-UNSA (confirmado)' if p['origen'] == 'BD-PIMS-UNSA' else p['origen']} | "
              f"{_corto(p['accion'], 120)}" for p in self.planes_abiertos()]
        l.append("Requisitos sin evidencia: " + ", ".join(f["Código de requisito"] for f in self.lista
                                                          if f["Resultado propuesto"] == "Sin evidencia"))
        l += self._contexto_bd()
        l.append("<<<FIN DE LOS DATOS>>>")
        # defensa: ningún nombre de persona registrado en la BD sale hacia el modelo, solo cargos
        return anonimizar("\n".join(l), self.bd.personas())

    def _contexto_bd(self) -> list[str]:
        """Equipo auditor (cargos), seguimiento con su motivo, incidentes del año y riesgos del periodo (BD-PIMS-UNSA)."""
        l, a = [], self.bd.auditoria(self.auditoria) or {}
        cargo = lambda t: (re.search(r"\((.+)\)\s*$", t.strip()) or re.search(r"(.+)", t)).group(1)  # noqa: E731
        if a:
            l.append(f"Auditoría seleccionada {self.auditoria}: {a.get('name', '')}. Fechas {a.get('start_date')} a "
                     f"{a.get('end_date')}. Auditor líder (cargo): {cargo(a.get('lead_auditor') or '—')}. Equipo "
                     "auditor (cargos): " + "; ".join(cargo(x) for x in (a.get("audit_team") or "").split(";") if x.strip())
                     + f". Áreas involucradas: {a.get('involved_areas') or '—'}. Objetivo: {_corto(a.get('objective') or '', 200)}")
        if self.seguimiento:
            l.append("Seguimiento de hallazgos anteriores (ISO 19011 6.7). Cómo se decidió: «regla del programa» = por el "
                     "avance y el plazo de la acción en core_auditactionplan; «SK-02 (N)» o «SK-02 (O)» = el modelo volvió a "
                     "evaluar el requisito en esta auditoría y lo clasificó N u O, por eso la acción no fue eficaz aunque el "
                     "documento se haya modificado; la evidencia es la cita en que se basó. Hallazgo | requisito | acción "
                     "comprometida | plazo | resultado | cómo se decidió | evidencia | reapertura:")
            l += [f"- {f.get('Hallazgo')} | {f.get('Requisito (edición)', '')} | {_corto(f.get('Acción comprometida', ''), 120)}"
                  f" | {f.get('Plazo', '')} | {f.get('Resultado')} | {f.get('Origen del resultado', '')} | "
                  f"{_corto(f.get('Evidencia', ''), 220)} | {f.get('Reapertura', '—')}" for f in self.seguimiento]
        anio = str(a.get("start_date") or "")[:4] or str(date.today().year)
        tipos = {"UA": "acceso no autorizado", "DL": "fuga o pérdida de datos", "MW": "malware", "PH": "phishing",
                 "DS": "denegación de servicio", "HE": "error humano", "DV": "robo o pérdida de dispositivo", "OT": "otro"}
        niv = {"L": "baja", "M": "media", "H": "alta", "C": "crítica"}
        est = {"O": "abierto", "P": "en proceso", "C": "cerrado"}
        inc = self.bd.incidentes(f"{anio}-01-01", f"{anio}-12-31")
        l.append(f"Incidentes registrados en {anio} (core_incident): {len(inc)} — código | fecha | tipo | severidad | "
                 "estado | ¿datos personales? | título:")
        l += [f"- {i['incident_code']} | {i['incident_date']} | {tipos.get(i['incident_type'], i['incident_type'])} | "
              f"{niv.get(i['severity'], i['severity'])} | {est.get(i['status'], i['status'])} | "
              f"{'sí' if i.get('involves_personal_data') else 'no'} | {_corto(i.get('title') or '', 90)}" for i in inc]
        rs = sorted(self.bd.riesgos(str(a.get("start_date") or date.today())), key=lambda r: -(r["controlled_score"] or 0))
        nivel_r = {"L": "bajo", "M": "medio", "H": "alto", "C": "extremo"}
        l.append(f"Riesgos de privacidad del periodo vigente (core_riskevaluation): {len(rs)} — código | nivel | "
                 "puntaje | dueño (cargo) | descripción:")
        altos = [f"{r['risk_code']} ({nivel_r.get(r['controlled_severity'])})" for r in rs if r["controlled_severity"] in ("H", "C")]
        l.append(f"Riesgos de nivel alto o superior (alto + extremo): {len(altos)} — " + ", ".join(altos))
        l += [f"- {r['risk_code']} | {nivel_r.get(r['controlled_severity'], r['controlled_severity'])} | "
              f"{r['controlled_score']} | {r.get('risk_owner') or '—'} | {_corto(r.get('description') or '', 90)}" for r in rs]
        return l


# ---------- respuestas de los implicados (decisión 4 del equipo) ----------
# core_auditactionplan es AUD -> ACC (BD-PIMS-UNSA_Modelo_de_datos.md §3.1): lo que se necesita para cumplir una
# acción se registra para Acciones Correctivas. core_training* es de CAP: una necesidad de capacitación se deriva a
# ese agente; el de Auditoría no escribe en sus tablas.
CATEGORIAS = [
    ("capacitación", "CAP", r"capacit|formaci|curso|taller|entrenamiento|induccion|inducción|aprender|conocimiento"),
    ("recursos", "ACC", r"presupuest|recurso|personal|contratar|equipo|licencia|herramienta|software|servidor"),
    ("plazo", "ACC", r"plazo|prorroga|prórroga|tiempo|fecha|ampliaci"),
    ("apoyo de otra área", "ACC", r"apoyo|coordinaci|\boti\b|jurídic|juridic|asesor|otra área|otra oficina"),
]
DESTINO = {"CAP": "Capacitación (core_training / core_trainingassignment)",
           "ACC": "Acciones Correctivas (plan de acción, core_auditactionplan)"}


def clasificar_necesidad(texto: str) -> list[dict]:
    t = texto.lower()
    out = [{"categoria": c, "agente": a, "destino": DESTINO[a]} for c, a, rx in CATEGORIAS if re.search(rx, t)]
    return out or [{"categoria": "otra", "agente": "ACC", "destino": DESTINO["ACC"]}]
