"""Story diario do Forjado (09:00): rodizio das artes em stories/ (s01.jpg, s02.jpg, ...).

  python ferramentas/stories.py proximo            -> imprime o arquivo da vez, ou JA_POSTADO_HOJE
  python ferramentas/stories.py registrar ARQ ID   -> anota no stories/registro.txt (ID pode ser "timeout")

Para incluir artes novas, basta pôr sNN.jpg em stories/: entram no rodizio sozinhas.
"""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent / "stories"
REG = PASTA / "registro.txt"
URL = "https://caioramom95-arch.github.io/progresso-diario-midia/stories/"


def hoje() -> str:
    return datetime.now(timezone(timedelta(hours=-3))).strftime("%Y-%m-%d")


def linhas() -> list[list[str]]:
    return [[c.strip() for c in l.split("|")] for l in REG.read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")]


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "proximo":
        if (PASTA / "PAUSADO").exists():  # dono posta o story a mao (com adesivo de link)
            print("JA_POSTADO_HOJE (pausado: story manual)")
            return 0
        regs = linhas()
        if any(r[0] == hoje() for r in regs):
            print("JA_POSTADO_HOJE")
            return 0
        artes = sorted(p.name for p in PASTA.glob("s*.jpg"))
        ultimo = regs[-1][1] if regs else None
        i = (artes.index(ultimo) + 1) % len(artes) if ultimo in artes else 0
        print(artes[i])
        print(URL + artes[i])
        return 0
    if cmd == "registrar" and len(sys.argv) == 4:
        with REG.open("a", encoding="utf-8") as f:
            f.write(f"{hoje()} | {sys.argv[2]} | {sys.argv[3]}\n")
        print("OK")
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
