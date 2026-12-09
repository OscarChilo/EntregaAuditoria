# Cuadros de evaluación y tratamiento de riesgos de privacidad — periodo 2025

> **DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.** Elaborado para el TIF de Auditoría de Sistemas (UNSA, 2026-B). No es un documento oficial de la Universidad Nacional de San Agustín de Arequipa. Unidades, personas, cargos, correos y cifras son ficticios.

| Campo | Valor |
|---|---|
| Código | SIM-PIMS-29 |
| Versión | 3.0 |
| Fecha de aprobación | 2025-06-30 |
| Elaborado por | Oficina de Protección de Datos Personales (OPDP) |
| Aprobado por | Jefa de la OPDP |
| Clasificación | Uso interno |

## 1. Propósito

Registrar la evaluación (apéndice 1) y el tratamiento (apéndice 2) de los riesgos de privacidad del periodo 2025, según la metodología SIM-PIMS-04 y la cláusula 6.1.2, 6.1.3, 8.2 y 8.3 de ISO/IEC 27001, con los requisitos adicionales de la cláusula 5 de ISO/IEC 27701:2019. Periodo de evaluación: abril a junio de 2025 (cierre 2025-06-30).

## 2. Resumen

3 riesgo(s) prioritario(s) (alto o extremo). Los demás riesgos del periodo son de nivel medio o bajo y se aceptaron con seguimiento; su detalle está en el módulo de Riesgos del Sistema PIMS-UNSA.

## 3. Cuadro de evaluación de riesgos

Escala de 1 a 4 para la consecuencia y la probabilidad; nivel = consecuencia × probabilidad (SIM-PIMS-04 §4).

| N.° | Activo | Amenaza | Vulnerabilidad | Dueño del riesgo | Consecuencia | Probabilidad | Nivel | Controles existentes |
|---|---|---|---|---|---|---|---|---|
| R-01 | ACT-SRV-002 Correo institucional en la nube | Correo institucional en la nube con buzones mal configurados | Buzones compartidos con permisos amplios | Jefe de la OTI | 3 | 2 | Medio (6) | Revisión de la OTI a pedido |
| R-02 | ACT-SRV-001 Plataforma de aulas virtuales en la nube | Nueva plataforma de aulas virtuales sin contrato de encargo | Contrato de encargo no trasladado al proveedor nuevo | Jefa de la Oficina de Asesoría Jurídica | 3 | 3 | Alto (9) | Términos de servicio del proveedor |
| R-03 | ACT-INF-002 Sistema académico (matrícula y registro) | Envío de datos personales por correo sin cifrar | Adjuntos con datos personales sin cifrar | Jefe de la OTI | 3 | 3 | Alto (9) | Correo institucional con TLS |

## 4. Cuadro de tratamiento de riesgos

| Riesgo | Nivel antes | Opción | Controles | Responsable | Plazo | Avance / estado | Nivel residual esperado |
|---|---|---|---|---|---|---|---|
| R-01 Correo institucional en la nube con buzones mal configurados | Medio (6) | Mitigar | Revisión semestral de la configuración de buzones | Jefe de la OTI | 2025-12-31 | Cerrado | Medio o bajo |
| R-02 Nueva plataforma de aulas virtuales sin contrato de encargo | Alto (9) | Mitigar | Contrato de encargo con el proveedor nuevo (HAL-2025-001) | Jefa de la Oficina de Asesoría Jurídica | 2025-12-31 | Cerrado | Medio o bajo |
| R-03 Envío de datos personales por correo sin cifrar | Alto (9) | Mitigar | Cifrado de adjuntos y uso de enlaces con permisos | Jefe de la OTI | 2025-12-31 | Cerrado | Medio o bajo |

## 5. Aprobación

Cuadros elaborados por la OPDP con los dueños de proceso en la sesión de calibración del 2025-06-30 y presentados al CPSI.

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2019-08-30 | Periodo 2019 (primera evaluación). |
| 1.1 | 2020-06-30 | Periodo 2020. |
| 1.2 | 2021-06-30 | Periodo 2021. |
| 2.0 | 2022-06-30 | Periodo 2022. |
| 2.1 | 2023-06-30 | Periodo 2023. |
| 2.2 | 2024-06-28 | Periodo 2024. |
| 3.0 | 2025-06-30 | Periodo 2025. |
