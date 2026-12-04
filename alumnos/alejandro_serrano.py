from pathlib import Path
import time


FRAMES = [
    "(•_•)",
    "( •_•)>⌐■-■",
    "(⌐■_■)",
]
def animar_gafas(segundos=5, delay=0.5):
    fin = time.time() + segundos
    i = 0
    print("\033[?25l", end="")                  # oculta el cursor
    try:
        while time.time() < fin:
            print("\033[H\033[J", end="")       # cursor arriba + limpia
            print(FRAMES[i % len(FRAMES)], flush=True)
            i += 1
            time.sleep(delay)
    finally:
        print("\033[?25h", end="")  


def saludar():
    animar_gafas(5)
    print("Hola, soy Alejandro y Hola chicos, ¿sabían que, en términos de reproducción de Pokémon masculinos y femeninos, Vaporeon es el Pokémon más compatible para humanos? No solo están en el grupo de huevos de campo, que en su mayoría está compuesto por mamíferos, los Vaporeon tienen un promedio de 3 03 de alto y 63.9 libras. Esto significa que son lo suficientemente grandes como para poder manejar penes humanos, y con su impresionante Estadísticas base para HP y acceso a Acid Armor, puedes ser rudo con uno. Debido a su biología principalmente basada en agua, no tengo ninguna duda de que un Vaporeon excitado sería increíblemente húmedo, tan húmedo que fácilmente podrías tener sexo con uno. durante horas sin dolor. También pueden aprender los movimientos Attract, Baby-Doll Eyes, Captivate, Charm y Tail Whip, además de no tener pelaje para ocultar los pezones, por lo que sería increíblemente fácil para uno atraparte en el estado de ánimo. Con sus habilidades de absorción de agua e hidratación, pueden recuperarse fácilmente de la fatiga con suficiente agua. Ningún otro Pokémon se acerca a este nivel de compatibilidad. Además, como dato curioso, si sacas lo suficiente, puedes hacer que tu Vaporeon se vuelva blanco")
    ruta = Path(__file__).parent / "arte.txt"
    with open(ruta, encoding="utf-8") as f:
        print(f.read())

