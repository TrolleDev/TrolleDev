"""Dibuja las tarjetas de proyectos y de estadísticas del perfil con los datos públicos de GitHub.

En la Action:  GITHUB_TOKEN=... python estadisticas.py TrolleDev assets
En local:      python estadisticas.py TrolleDev assets --datos datos.json

Las métricas se calculan como en GHStats (https://ghstats.dev): las estrellas y los
lenguajes suman los repositorios públicos que no son forks, y los commits y las
contribuciones son los del último año.
"""
import json
import math
import os
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

CONSULTA = """
query($usuario: String!) {
  user(login: $usuario) {
    contributionsCollection {
      totalCommitContributions
      contributionCalendar { totalContributions }
    }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes {
        name
        stargazerCount
        languages(first: 20, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""

FUENTE = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
TEMAS = {
    "dark": dict(fondo="#0a1a1f", fondo2="#070d16", caja="#0f2a30", borde="#22484a", tinta="#f3efe6",
                 suave="#a9bac2", acento="#5eead4", otros="#5b6b73",
                 colores=dict(Shell="#00a888", Python="#338ced", Makefile="#e76624",
                              Dockerfile="#9887ef", Go="#d28e05", HCL="#e24d8b")),
    "light": dict(fondo="#f5fbfa", fondo2="#eaf4f6", caja="#ffffff", borde="#cfe2e0", tinta="#0b1720",
                  suave="#4d5d6c", acento="#0f766e", otros="#8a99a3",
                  colores=dict(Shell="#00b894", Python="#257de0", Makefile="#f47230",
                               Dockerfile="#6a4ce2", Go="#f2a600", HCL="#ee7fac")),
}
# Octicons (MIT), los mismos iconos que usa GHStats
ICONOS = {
    "contribuciones": "M1.5 1.75V13.5h13.75a.75.75 0 0 1 0 1.5H.75a.75.75 0 0 1-.75-.75V1.75a.75.75 0 0 1 1.5 0zm14.28 2.53-5.25 5.25a.75.75 0 0 1-1.06 0L7 7.06 4.28 9.78a.751.751 0 0 1-1.042-.018.751.751 0 0 1-.018-1.042l3.25-3.25a.75.75 0 0 1 1.06 0L10 7.94l4.72-4.72a.751.751 0 0 1 1.042.018.751.751 0 0 1 .018 1.042z",
    "commits": "M11.93 8.5a4.002 4.002 0 0 1-7.86 0H.75a.75.75 0 0 1 0-1.5h3.32a4.002 4.002 0 0 1 7.86 0h3.32a.75.75 0 0 1 0 1.5h-3.32zM8 10.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z",
    "repos": "M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 0 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8zm-8 11h8v1.5h-8a1 1 0 0 1 0-2z",
    "estrellas": "M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046 2.97.719 4.192a.75.75 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25z",
}


# Tarjetas de arriba del perfil. El texto va partido en líneas de unos 48 caracteres.
PROYECTOS = {
    "linux": dict(
        repo="Linux-Sysadmin-Bash-and-Shell", titulo="Linux Sysadmin", nota="82 pruebas en CI",
        texto=["Infraestructura de servidores Linux y Windows con", "herramientas optimizadas para empresas: Active",
               "Directory, DMZ, copias cifradas y RAID 1."],
        stack="Bash · Samba · nftables · Duplicity · LVM"),
    "mcp": dict(
        repo="TFG-Servidor-MCP", titulo="Servidor MCP para Odoo", nota="TFG",
        texto=["Le pides a Claude o Gemini «crea una tarea para", "el viernes» y aparece en Odoo. El borrado viene",
               "desactivado y el acceso remoto admite token."],
        stack="Python · MCP · Docker · XML-RPC"),
}


def descargar(usuario, token):
    peticion = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": CONSULTA, "variables": {"usuario": usuario}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "estadisticas-perfil"})
    with urllib.request.urlopen(peticion, timeout=30) as respuesta:
        cuerpo = json.load(respuesta)
    if cuerpo.get("errors"):
        raise SystemExit(f"GitHub ha devuelto un error: {cuerpo['errors']}")
    return cuerpo["data"]["user"]


def resumir(datos, usuario):
    repos = datos["repositories"]
    lenguajes = {}
    for repo in repos["nodes"]:
        if repo["name"].lower() == usuario.lower():
            continue  # el repositorio del perfil no cuenta como código
        for arista in repo["languages"]["edges"]:
            nombre = arista["node"]["name"]
            lenguajes[nombre] = lenguajes.get(nombre, 0) + arista["size"]
    orden = sorted(lenguajes.items(), key=lambda par: -par[1])
    if len(orden) > 4:
        orden = orden[:3] + [("Otros", sum(tam for _, tam in orden[3:]))]
    actividad = datos["contributionsCollection"]
    return {
        "contribuciones": actividad["contributionCalendar"]["totalContributions"],
        "commits": actividad["totalCommitContributions"],
        "repos": repos["totalCount"],
        "estrellas": sum(repo["stargazerCount"] for repo in repos["nodes"]),
        "lenguajes": orden,
    }


def porcentaje(parte, total):
    return f"{parte / total * 100:.1f}".replace(".", ",") + " %"


def tarjeta(r, t):
    # Números, en dos filas de dos a la derecha
    cajas = ""
    for i, (clave, titulo, nota) in enumerate((
            ("contribuciones", "Contribuciones", "último año"), ("commits", "Commits", "último año"),
            ("repos", "Repositorios", "públicos"), ("estrellas", "Estrellas", "recibidas"))):
        x, y = 424 + i % 2 * 201, 28 + i // 2 * 149
        numero = f"{r[clave]:,}".replace(",", ".")
        cajas += (
            f'<g class="c" style="animation-delay:{i * .12:.2f}s">'
            f'<rect x="{x}" y="{y}" width="187" height="135" rx="14" fill="{t["caja"]}" stroke="{t["borde"]}"/>'
            f'<svg x="{x + 16}" y="{y + 18}" width="18" height="18" viewBox="0 0 16 16"><path fill="{t["acento"]}" d="{ICONOS[clave]}"/></svg>'
            f'<text class="t" x="{x + 42}" y="{y + 33}">{titulo}</text>'
            f'<text class="n" x="{x + 15}" y="{y + 93}">{numero}</text>'
            f'<text class="s" x="{x + 16}" y="{y + 118}">{nota}</text></g>')

    # Lenguajes, en un círculo a la izquierda
    cx, cy, radio, grosor = 144, 170, 90, 32
    vuelta = 2 * math.pi * radio
    lista, total = r["lenguajes"], sum(tam for _, tam in r["lenguajes"])
    hueco = 3 if len(lista) > 1 else 0
    libre = vuelta - hueco * len(lista)
    tramos = [max(8.0, libre * tam / total) for _, tam in lista]
    tramos[0] -= sum(tramos) - libre
    anillo, leyenda, inicio = "", "", hueco / 2
    for i, ((nombre, tam), tramo) in enumerate(zip(lista, tramos)):
        color = t["colores"].get(nombre, t["otros"])
        anillo += (f'<circle cx="{cx}" cy="{cy}" r="{radio}" stroke="{color}" '
                   f'stroke-dasharray="{tramo:.2f} {vuelta:.2f}" stroke-dashoffset="{-inicio:.2f}"/>')
        inicio += tramo + hueco
        y = 98 + i * 56
        leyenda += (f'<circle cx="284" cy="{y - 6}" r="6" fill="{color}"/>'
                    f'<text class="t" x="299" y="{y}">{escape(nombre)}</text>'
                    f'<text class="s" x="299" y="{y + 22}">{porcentaje(tam, total)}</text>')
    resumen = ", ".join(f"{nombre} {porcentaje(tam, total)}" for nombre, tam in lista)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 340" role="img" aria-labelledby="t d">
<title id="t">Estadísticas de GitHub</title>
<desc id="d">{r["contribuciones"]} contribuciones y {r["commits"]} commits en el último año, {r["repos"]} repositorios públicos y {r["estrellas"]} estrellas. Lenguajes: {escape(resumen)}.</desc>
<defs>
<linearGradient id="f" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["fondo"]}"/><stop offset="1" stop-color="{t["fondo2"]}"/></linearGradient>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d8a74"/><stop offset=".5" stop-color="#17635f"/><stop offset="1" stop-color="#25589a"/></linearGradient>
<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="280" height="340"><circle class="g" cx="{cx}" cy="{cy}" r="{radio}" fill="none" stroke="#fff" stroke-width="{grosor + 4}" stroke-dasharray="{vuelta:.2f}" transform="rotate(-90 {cx} {cy})"/></mask>
</defs>
<style>
text{{font-family:{FUENTE};fill:{t["tinta"]}}}
.t{{font-size:18px;font-weight:600}}
.n{{font-size:54px;font-weight:800}}
.p{{font-size:34px;font-weight:800}}
.s{{font-size:16px;fill:{t["suave"]}}}
.c{{animation:c .5s ease-out both}}
.g{{animation:g 1.4s .2s cubic-bezier(.3,.7,.2,1) both}}
@keyframes c{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:none}}}}
@keyframes g{{from{{stroke-dashoffset:{vuelta:.2f}}}to{{stroke-dashoffset:0}}}}
@media (prefers-reduced-motion:reduce){{.c,.g{{animation:none}}}}
</style>
<rect x="1.5" y="1.5" width="837" height="337" rx="20" fill="url(#f)" stroke="url(#b)" stroke-width="3"/>
<g mask="url(#m)"><g fill="none" stroke-width="{grosor}" transform="rotate(-90 {cx} {cy})">{anillo}</g></g>
<text class="p" x="{cx}" y="{cy + 5}" text-anchor="middle">{porcentaje(lista[0][1], total)}</text>
<text class="s" x="{cx}" y="{cy + 30}" text-anchor="middle">{escape(lista[0][0])}</text>
<text class="s" x="278" y="58">Lenguajes</text>
{leyenda}
{cajas}
</svg>
'''


def proyecto(p, repo, t):
    """Tarjeta de un repositorio, parecida a las que GitHub fija al final del perfil."""
    lenguaje = repo["languages"]["edges"][0]["node"]["name"]
    color, estrellas = t["colores"].get(lenguaje, t["otros"]), repo["stargazerCount"]
    lineas = "".join(f'<text class="d" x="22" y="{74 + i * 22}">{escape(linea)}</text>'
                     for i, linea in enumerate(p["texto"]))
    fin = 40 + len(lenguaje) * 8.2  # donde acaba el nombre del lenguaje, aproximado
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 416 212" role="img" aria-labelledby="t d">
<title id="t">{escape(p["titulo"])}</title>
<desc id="d">{escape(" ".join(p["texto"]))} {escape(p["stack"])}. {estrellas} estrellas.</desc>
<defs>
<linearGradient id="f" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["fondo"]}"/><stop offset="1" stop-color="{t["fondo2"]}"/></linearGradient>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d8a74"/><stop offset=".5" stop-color="#17635f"/><stop offset="1" stop-color="#25589a"/></linearGradient>
</defs>
<style>
text{{font-family:{FUENTE};fill:{t["tinta"]}}}
.h{{font-size:20px;font-weight:700;fill:{t["acento"]}}}
.d{{font-size:15px}}
.k{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:13.5px;fill:{t["suave"]}}}
.s{{font-size:14.5px;fill:{t["suave"]}}}
</style>
<rect x="1.25" y="1.25" width="413.5" height="201.5" rx="16" fill="url(#f)" stroke="url(#b)" stroke-width="2.5"/>
<svg x="22" y="25" width="19" height="19" viewBox="0 0 16 16"><path fill="{t["acento"]}" d="{ICONOS["repos"]}"/></svg>
<text class="h" x="50" y="41">{escape(p["titulo"])}</text>
{lineas}
<text class="k" x="22" y="149">{escape(p["stack"])}</text>
<circle cx="28" cy="177" r="6" fill="{color}"/><text class="s" x="40" y="182">{escape(lenguaje)}</text>
<svg x="{fin + 14:.0f}" y="169" width="15" height="15" viewBox="0 0 16 16"><path fill="{t["suave"]}" d="{ICONOS["estrellas"]}"/></svg>
<text class="s" x="{fin + 34:.0f}" y="182">{estrellas}</text>
<text class="s" x="394" y="182" text-anchor="end">{escape(p["nota"])}</text>
</svg>
'''


def main():
    usuario, salida = sys.argv[1], Path(sys.argv[2])
    if "--datos" in sys.argv:
        datos = json.loads(Path(sys.argv[sys.argv.index("--datos") + 1]).read_text(encoding="utf-8"))
    else:
        datos = descargar(usuario, os.environ["GITHUB_TOKEN"])
    resumen = resumir(datos, usuario)
    repos = {repo["name"]: repo for repo in datos["repositories"]["nodes"]}
    # Primero se dibujan todas y después se guardan: si algo falla, se conservan las anteriores
    tarjetas = {}
    for tema, colores in TEMAS.items():
        tarjetas[f"estadisticas-{tema}.svg"] = tarjeta(resumen, colores)
        for clave, p in PROYECTOS.items():
            tarjetas[f"proyecto-{clave}-{tema}.svg"] = proyecto(p, repos[p["repo"]], colores)
    for archivo, svg in tarjetas.items():
        (salida / archivo).write_text(svg, encoding="utf-8", newline="\n")
    print(resumen)


if __name__ == "__main__":
    main()
