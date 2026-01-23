import pytest

from notas_musicais.acordes import acorde

"""
acorde C

I  - III - V
C    E     G

{'notas': ['C', 'E', 'G'], 'graus': ['I', 'III', 'V']
"""


@pytest.mark.parametrize(
    'nota,esperado',
    [
        ('C', ['C', 'E', 'G']),
        ('Cm', ['C', 'D#', 'G']),
        ('Cº', ['C', 'D#', 'F#']),
        ('C+', ['C', 'E', 'G#']),
        ('Cm+', ['C', 'D#', 'G#']),
        ('F#', ['F#', 'A#', 'C#']),
    ],
)
def test_deve_retornar_as_notas_correspondentes(nota, esperado):
    notas, _ = acorde(nota).values()

    assert esperado == notas


@pytest.mark.parametrize(
    'cifra,esperado',
    [
        ('C', ['I', 'III', 'V']),
        ('Cm', ['I', 'III-', 'V']),
        ('Cº', ['I', 'III-', 'V-']),
        ('C+', ['I', 'III', 'V+']),
        ('Cm+', ['I', 'III-', 'V+']),
    ],
)
def test_deve_retornar_os_graus_correspondentes(cifra, esperado):

    _, graus = acorde(cifra).values()

    assert esperado == graus
