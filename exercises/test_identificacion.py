"""
Tests de validación de identificación ecuatoriana — el ORÁCULO del Ejercicio 1.

Tu tarea: implementar dos funciones en un módulo `validacion.py`:

    validar_cedula(numero: str) -> bool   # True si es una cédula ecuatoriana válida (10 díg.)
    validar_ruc(numero: str)    -> bool   # True si es un RUC ecuatoriano válido (13 díg.)

Estos tests son tu única fuente de verdad. Hazlos pasar:  `pytest test_identificacion.py`

NO está aquí el algoritmo, a propósito. Para deducirlo, la referencia canónica es
la página de Oracle citada en `01-tipos-e-identificacion.md`. Pero recuerda: ningún
documento te da todo. La cédula de 10 dígitos no aparece deletreada ahí; tendrás que
extrapolar la regla del "DNI + verificador módulo 10" que Oracle describe para el RUC
de persona natural.

Procedencia de los casos:
  [ORACLE]  copiados literalmente de los ejemplos de la página de Oracle (datos reales).
  [GEN]     generados por una implementación de referencia y verificados consistentes
            con los ejemplos [ORACLE]. No inventados a mano.

Nota didáctica: Oracle etiqueta `5790185783001` como "invalid check digit", pero en
realidad es inválido por la PROVINCIA 57 (no existe; válidas 01–24 y 30). Hasta la
fuente canónica se equivoca en el *motivo*. Confía en el veredicto verificado, no en
la razón que alguien afirme.
"""

import pytest

try:
    from validacion import validar_cedula, validar_ruc
except ImportError:  # aún no implementado
    pytest.skip("Falta implementar validacion.py", allow_module_level=True)


# ----------------------------- CÉDULAS (10 dígitos) -----------------------------

CEDULAS_VALIDAS = [
    "1712345675",  # [GEN] provincia 17
    "1700102039",  # [GEN] provincia 17
    "1804455663",  # [GEN] provincia 18
    "0109988774",  # [GEN] provincia 01
    "2212345678",  # [GEN] provincia 22
    "0500123492",  # [GEN] provincia 05
]

CEDULAS_INVALIDAS = [
    "1712345670",   # [GEN] dígito verificador incorrecto (el correcto termina en 5)
    "0012345675",   # [GEN] provincia 00 inexistente
    "2512345675",   # [GEN] provincia 25 inexistente (válidas 01–24, 30)
    "1762345675",   # [GEN] tercer dígito 6 (una cédula exige 0–5)
    "171234567",    # [GEN] muy corta (9 dígitos)
    "17123456755",  # [GEN] muy larga (11 dígitos)
    "17123456X5",   # [GEN] carácter no numérico
]


@pytest.mark.parametrize("numero", CEDULAS_VALIDAS)
def test_cedula_valida(numero):
    assert validar_cedula(numero) is True


@pytest.mark.parametrize("numero", CEDULAS_INVALIDAS)
def test_cedula_invalida(numero):
    assert validar_cedula(numero) is False


# ------------------------------- RUC (13 dígitos) -------------------------------

RUCS_VALIDOS = [
    "1790085783001",  # [ORACLE] sociedad privada (3er dígito 9)
    "1760001040001",  # [ORACLE] entidad pública (3er dígito 6)
    "1790001237001",  # [GEN] sociedad privada
    "0991122338001",  # [GEN] sociedad privada
    "0162345670001",  # [GEN] entidad pública
    "1712345675001",  # [GEN] persona natural (cédula + 001)
    "1700102039001",  # [GEN] persona natural (cédula + 001)
]

RUCS_INVALIDOS = [
    "AR1234567",       # [ORACLE] no numérico / longitud
    "5790185783001",   # [ORACLE] inválido — realmente por provincia 57 (ver nota arriba)
    "4750185783001",   # [ORACLE] inválido — provincia 47 / 3er dígito no es 6 ni 9
    "17900857A3001",   # [GEN] carácter no numérico
    "179008578300",    # [GEN] muy corto (12 dígitos)
    "17900857830011",  # [GEN] muy largo (14 dígitos)
    "9990085783001",   # [GEN] provincia 99 inexistente
    "1790001239001",   # [GEN] dígito verificador incorrecto
    "1790001237000",   # [GEN] establecimiento 000 (debe ser ≥ 001)
    "1770085783001",   # [GEN] tercer dígito 7 (no corresponde a ningún tipo de RUC)
]


@pytest.mark.parametrize("numero", RUCS_VALIDOS)
def test_ruc_valido(numero):
    assert validar_ruc(numero) is True


@pytest.mark.parametrize("numero", RUCS_INVALIDOS)
def test_ruc_invalido(numero):
    assert validar_ruc(numero) is False
