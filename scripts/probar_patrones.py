"""Compara la frecuencia de patrones de escritura entre textos humanos y textos de IA.

Uso:
    python probar_patrones.py carpeta_humano carpeta_ia [carpeta_3 ...]

Cada carpeta contiene ficheros .txt o .md. El script cuenta cuántas veces aparece
cada patrón en cada grupo y lo divide por cada 1.000 palabras, para poder comparar
grupos de distinto tamaño. Un patrón sirve para detectar IA si es mucho más
frecuente en la IA que en los textos humanos del mismo registro.

Las expresiones regulares son aproximadas: revisa siempre algunos aciertos a mano
antes de sacar conclusiones (opción --ver "nombre del patrón").
"""
import argparse
import pathlib
import re
import statistics

I = re.IGNORECASE

PATRONES = {
    # Validados en la prueba
    "G2 dos puntos de revelación": (r"[a-záéíóúñ]{3,}: [a-záéíóúñ¿]", 0),
    "G11 punto y coma": (r";", 0),
    "G5 raya": (r"—|–", 0),
    # Dependen del registro
    "G1 gerundio tras coma": (r",[ \t]+(?:\w+[ \t]+)?\w{3,}(?:ando|iendo)\b", I),
    "B4 pasiva perifrástica": (r"\b(?:fue|fueron|ha sido|han sido|será|serán|van a ser|va a ser)\s+\w+(?:ado|ido|ada|ida|ados|idos|adas|idas)\b", I),
    # Probables
    "G6 apertura y cierre ceremoniosos": (r"espero que (?:este (?:mensaje|correo) (?:te|le) encuentre|estés)|me pongo en contacto|me dirijo a (?:usted|vosotros|ti)|quedo a (?:tu|su|vuestra) (?:entera )?disposición|un cordial saludo|atentamente", I),
    "G7 muletillas": (r"en el panorama actual|en este contexto|en definitiva|a nivel de|pone(?:r)? el foco|aportar valor|\basimismo\b|por su parte", I),
    "G8 adverbios intensificadores": (r"\b(?:enormemente|significativamente|plenamente|sinceramente|profundamente|perfectamente)\b", I),
    "C1 importancia inflada": (r"(?:juega|desempeña)\w* un papel|papel (?:crucial|fundamental|clave)|marca un antes y un después", I),
    "A1 no solo / no es X, sino": (r"no (?:solo|sólo|se trata (?:solo )?de)\b[^.]{0,80}?\bsino\b|\bno es [^.,]{1,40}[:,] es\b", I),
    "B1 tríada A, B y C": (r"\b\w{4,}, \w{4,}(?: \w+)? y \w{4,}\b", I),
    "D1 negrita markdown": (r"\*\*[^*]+\*\*", 0),
    "E1 restos de chatbot": (r"excelente pregunta|espero que te sea de ayuda|si quieres, puedo|¿y tú\?", I),
    # Controles: fórmulas humanas corrientes
    "control: fórmulas corrientes": (r"gracias de antemano|quedo a la espera|un saludo", I),
}


def leer(carpeta):
    textos = [p.read_text(encoding="utf-8") for p in sorted(pathlib.Path(carpeta).rglob("*")) if p.suffix in (".txt", ".md")]
    return "\n".join(textos)


def palabras(t):
    return len(re.findall(r"\w+", t))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("carpetas", nargs="+", help="carpetas con textos (una por grupo)")
    ap.add_argument("--ver", help="nombre exacto de un patrón para listar sus aciertos")
    a = ap.parse_args()

    grupos = {pathlib.Path(c).name: leer(c) for c in a.carpetas}
    n = {g: palabras(t) for g, t in grupos.items()}
    print("Palabras por grupo:", n)
    print(f"\n{'patrón (por cada 1.000 palabras)':40s}" + "".join(f"{g:>16s}" for g in grupos))
    for nombre, (pat, fl) in PATRONES.items():
        fila = "".join(f"{1000 * len(re.findall(pat, t, fl)) / max(n[g], 1):16.1f}" for g, t in grupos.items())
        print(f"{nombre:40s}{fila}")

    print(f"\n{'otras medidas':40s}" + "".join(f"{g:>16s}" for g in grupos))
    for nombre, f in {
        "palabras en -ción (por 1.000)": lambda t: 1000 * len(re.findall(r"\b\w{4,}ción\b", t, I)) / max(palabras(t), 1),
        "longitud media de frase": lambda t: statistics.mean(longitudes(t)),
        "frase más larga": lambda t: max(longitudes(t)),
    }.items():
        print(f"{nombre:40s}" + "".join(f"{f(t):16.1f}" for t in grupos.values()))

    if a.ver:
        pat, fl = PATRONES[a.ver]
        for g, t in grupos.items():
            for m in re.finditer(pat, t, fl):
                print(g, "|", t[max(0, m.start() - 50):m.end() + 30].replace("\n", " "))


def longitudes(t):
    return [palabras(s) for s in re.split(r"(?<=[.!?])\s+|\n", t) if palabras(s)] or [0]


if __name__ == "__main__":
    main()
