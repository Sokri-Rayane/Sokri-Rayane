"""Génère les SVG animés du profil GitHub de Rayane (aucune dépendance).

Les animations sont en CSS dans les SVG : GitHub les affiche dans un <img>.
Pas de JavaScript ni de police externe (GitHub les bloque).
"""
from pathlib import Path

ICI = Path(__file__).parent.parent
ASSETS = ICI / "assets"
ASSETS.mkdir(exist_ok=True)
POLICE = "'Segoe UI', system-ui, -apple-system, 'Helvetica Neue', Arial, sans-serif"
MONO = "'Cascadia Code', Consolas, 'SFMono-Regular', Menlo, monospace"


def ecrire(nom: str, contenu: str) -> None:
    (ASSETS / nom).write_text(contenu.strip() + "\n", encoding="utf-8")


def hero() -> str:
    sous_titres = [
        "Développeur full-stack freelance",
        "Next.js · TypeScript · Node · PostgreSQL",
        "Applis web &amp; mobile pour les entreprises",
        "Agents IA, automatisation, MCP",
        "Mods GTA V · FiveM · RageCoop",
        "Serveurs Minecraft Java &amp; Bedrock",
    ]
    n = len(sous_titres)
    duree = n * 3
    lignes = []
    for i, texte in enumerate(sous_titres):
        lignes.append(
            f'<text class="sub s{i}" x="80" y="214">{texte}</text>'
        )
    keyframes = []
    for i in range(n):
        debut = i / n * 100
        fin = (i + 1) / n * 100
        keyframes.append(
            f".s{i}{{animation:cycle {duree}s infinite;animation-delay:{i*3}s;opacity:0}}"
        )
    pct = 100 / n
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320">
  <defs>
    <linearGradient id="fond" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b1020"/><stop offset="1" stop-color="#111a35"/>
    </linearGradient>
    <linearGradient id="titre" x1="0" x2="1">
      <stop offset="0" stop-color="#7dd3fc"/><stop offset=".5" stop-color="#a78bfa"/><stop offset="1" stop-color="#34d399"/>
    </linearGradient>
    <radialGradient id="b1"><stop offset="0" stop-color="#6366f1" stop-opacity=".55"/><stop offset="1" stop-color="#6366f1" stop-opacity="0"/></radialGradient>
    <radialGradient id="b2"><stop offset="0" stop-color="#10b981" stop-opacity=".45"/><stop offset="1" stop-color="#10b981" stop-opacity="0"/></radialGradient>
    <clipPath id="arrondi"><rect width="1200" height="320" rx="22"/></clipPath>
  </defs>
  <style>
    .t{{font:800 64px {POLICE};fill:url(#titre)}}
    .sub{{font:500 30px {POLICE};fill:#cbd5e1}}
    .petit{{font:500 18px {MONO};fill:#64748b}}
    .blob1{{animation:flotte 9s ease-in-out infinite}}
    .blob2{{animation:flotte 11s ease-in-out infinite reverse}}
    .main{{transform-origin:890px 128px;animation:salut 2.4s ease-in-out infinite}}
    .curseur{{animation:clign 1s steps(1) infinite}}
    .ecrit{{animation:ecrire 2.2s steps(26) 1 both}}
    .point{{animation:pulse 2s ease-in-out infinite}}
    {''.join(keyframes)}
    @keyframes cycle{{0%{{opacity:0;transform:translateY(12px)}}3%,{pct-3:.1f}%{{opacity:1;transform:none}}{pct:.1f}%,100%{{opacity:0;transform:translateY(-12px)}}}}
    @keyframes flotte{{0%,100%{{transform:translate(0,0)}}50%{{transform:translate(60px,30px)}}}}
    @keyframes salut{{0%,60%,100%{{transform:rotate(0)}}10%,30%{{transform:rotate(16deg)}}20%,40%{{transform:rotate(-8deg)}}}}
    @keyframes clign{{50%{{opacity:0}}}}
    @keyframes ecrire{{from{{width:0}}to{{width:640px}}}}
    @keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
  </style>
  <g clip-path="url(#arrondi)">
    <rect width="1200" height="320" fill="url(#fond)"/>
    <circle class="blob1" cx="980" cy="70" r="260" fill="url(#b1)"/>
    <circle class="blob2" cx="220" cy="300" r="240" fill="url(#b2)"/>
    <g opacity=".07" stroke="#94a3b8">
      {''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="320"/>' for x in range(0, 1201, 60))}
      {''.join(f'<line x1="0" y1="{y}" x2="1200" y2="{y}"/>' for y in range(0, 321, 60))}
    </g>
  </g>
  <text class="petit" x="80" y="70">~/rayane $ whoami</text>
  <text class="t" x="80" y="150">Salut, moi c'est Rayane</text>
  <text class="main" x="862" y="150" font-size="58">👋</text>
  {''.join(lignes)}
  <rect class="curseur" x="80" y="236" width="14" height="4" fill="#34d399"/>
  <g transform="translate(80 270)">
    <circle class="point" cx="7" cy="-6" r="6" fill="#22c55e"/>
    <text x="22" y="0" font-family="{POLICE}" font-size="17" fill="#94a3b8">Disponible pour de nouvelles missions · France &amp; Algérie · à distance</text>
  </g>
</svg>"""


def separateur() -> str:
    return """
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="24" viewBox="0 0 1200 24">
  <defs>
    <linearGradient id="g" x1="0" x2="1">
      <stop offset="0" stop-color="#7dd3fc" stop-opacity="0"/>
      <stop offset=".5" stop-color="#a78bfa"/>
      <stop offset="1" stop-color="#34d399" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>.l{animation:glisse 4s linear infinite}@keyframes glisse{from{transform:translateX(-1200px)}to{transform:translateX(1200px)}}</style>
  <rect x="0" y="11" width="1200" height="2" fill="#1e293b"/>
  <rect class="l" x="0" y="10" width="1200" height="4" rx="2" fill="url(#g)"/>
</svg>"""


def terminal() -> str:
    lignes = [
        ("$", "cat ./profil.json", "#e2e8f0"),
        (" ", '{ "nom": "Rayane Sokri", "role": "Full-stack freelance",', "#a5b4fc"),
        (" ", '  "stack": ["Next.js", "TypeScript", "Node", "PostgreSQL", "C#/.NET"],', "#a5b4fc"),
        (" ", '  "en_ce_moment": "agents IA + serveurs MCP",', "#a5b4fc"),
        (" ", '  "langues": ["français", "anglais", "kabyle", "arabe"] }', "#a5b4fc"),
        ("$", "npm run livrer -- --qualite=max", "#e2e8f0"),
        ("✔", "build ok · tests ok · Lighthouse 100 · en ligne", "#34d399"),
    ]
    textes = []
    css = []
    for i, (invite, txt, couleur) in enumerate(lignes):
        y = 92 + i * 34
        delai = 0.6 + i * 0.9
        css.append(f".l{i}{{animation:apparait 12s {delai:.1f}s infinite;opacity:0}}")
        couleur_invite = "#34d399" if invite in "$✔" else couleur
        textes.append(
            f'<g class="l{i}"><text x="40" y="{y}" fill="{couleur_invite}">{invite}</text>'
            f'<text x="66" y="{y}" fill="{couleur}">{txt.replace("&", "&amp;")}</text></g>'
        )
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="350" viewBox="0 0 1200 350">
  <style>
    text{{font:500 19px {MONO}}}
    {''.join(css)}
    .c{{animation:clign 1s steps(1) infinite}}
    @keyframes apparait{{0%{{opacity:0;transform:translateX(-8px)}}4%,88%{{opacity:1;transform:none}}96%,100%{{opacity:0}}}}
    @keyframes clign{{50%{{opacity:0}}}}
  </style>
  <rect width="1200" height="350" rx="16" fill="#0d1117" stroke="#30363d"/>
  <rect width="1200" height="44" rx="16" fill="#161b22"/>
  <rect y="28" width="1200" height="16" fill="#161b22"/>
  <circle cx="30" cy="22" r="7" fill="#ff5f57"/><circle cx="54" cy="22" r="7" fill="#febc2e"/><circle cx="78" cy="22" r="7" fill="#28c840"/>
  <text x="600" y="28" text-anchor="middle" fill="#8b949e" style="font-size:15px">rayane@dev: ~</text>
  {''.join(textes)}
  <rect class="c" x="66" y="{92 + len(lignes) * 34 - 18}" width="11" height="22" fill="#e2e8f0"/>
</svg>"""


def carte(titre: str, texte: str, tags: list[str], emoji: str, c1: str, c2: str, nom: str, badge: str = "") -> None:
    puces = "".join(
        f'<g transform="translate({28 + i * 132} 170)"><rect width="120" height="30" rx="15" fill="#ffffff10" stroke="#ffffff22"/>'
        f'<text x="60" y="20" text-anchor="middle" font-family="{POLICE}" font-size="14" fill="#e2e8f0">{t}</text></g>'
        for i, t in enumerate(tags)
    )
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="580" height="220" viewBox="0 0 580 220">
  <defs>
    <linearGradient id="bord" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/>
    </linearGradient>
    <linearGradient id="lueur" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".14"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <clipPath id="cl"><rect x="2" y="2" width="576" height="216" rx="18"/></clipPath>
  </defs>
  <style>
    .reflet{{animation:passe 5s ease-in-out infinite}}
    .emoji{{transform-origin:520px 52px;animation:flotte 3s ease-in-out infinite}}
    @keyframes passe{{0%{{transform:translateX(-600px)}}60%,100%{{transform:translateX(700px)}}}}
    @keyframes flotte{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-6px)}}}}
  </style>
  <rect x="1" y="1" width="578" height="218" rx="19" fill="url(#bord)"/>
  <rect x="3" y="3" width="574" height="214" rx="17" fill="#0d1117"/>
  <g clip-path="url(#cl)"><rect class="reflet" x="0" y="0" width="160" height="220" fill="url(#lueur)" transform="skewX(-20)"/></g>
  <text class="emoji" x="500" y="66" font-size="40">{emoji}</text>
  <text x="28" y="58" font-family="{POLICE}" font-weight="800" font-size="28" fill="#f8fafc">{titre}</text>
  {badge_svg(badge, c1)}
  {''.join(f'<text x="28" y="{98 + j*24}" font-family="{POLICE}" font-size="17" fill="#94a3b8">{l}</text>' for j, l in enumerate(texte.split("|")))}
  {puces}
</svg>"""
    ecrire(nom, svg)


def badge_svg(texte: str, couleur: str) -> str:
    if not texte:
        return ""
    largeur = 18 + len(texte) * 9
    return (f'<g transform="translate(330 34)"><style>.bd{{animation:bat 1.6s ease-in-out infinite}}'
            f'@keyframes bat{{0%,100%{{opacity:1}}50%{{opacity:.45}}}}</style>'
            f'<rect class="bd" width="{largeur}" height="26" rx="13" fill="{couleur}" fill-opacity=".18" stroke="{couleur}"/>'
            f'<circle class="bd" cx="13" cy="13" r="4" fill="{couleur}"/>'
            f'<text x="24" y="18" font-family={POLICE!r} font-weight="700" font-size="13" fill="{couleur}">{texte}</text></g>')


def defilant(elements: list[str]) -> str:
    puces = []
    x = 0
    for e in elements:
        w = 30 + len(e) * 11
        puces.append(f'<g transform="translate({x} 0)"><rect width="{w}" height="40" rx="20" fill="#161b22" stroke="#30363d"/>'
                     f'<text x="{w/2}" y="26" text-anchor="middle" font-family={POLICE!r} font-size="17" fill="#c9d1d9">{e}</text></g>')
        x += w + 14
    bande = "".join(puces)
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="60" viewBox="0 0 1200 60">
  <defs><linearGradient id="fondu" x1="0" x2="1"><stop offset="0" stop-color="#0d1117"/><stop offset=".08" stop-color="#0d1117" stop-opacity="0"/><stop offset=".92" stop-color="#0d1117" stop-opacity="0"/><stop offset="1" stop-color="#0d1117"/></linearGradient></defs>
  <style>.piste{{animation:defile {len(elements)*2.2:.0f}s linear infinite}}@keyframes defile{{from{{transform:translateX(0)}}to{{transform:translateX(-{x}px)}}}}</style>
  <g transform="translate(0 10)"><g class="piste">{bande}<g transform="translate({x} 0)">{bande}</g></g></g>
  <rect width="1200" height="60" fill="url(#fondu)"/>
</svg>"""


def chiffres(stats: list[tuple[str, str]]) -> str:
    blocs = []
    for i, (val, lib) in enumerate(stats):
        x = 40 + i * 290
        blocs.append(
            f'<g transform="translate({x} 40)"><g class="b{i}"><text font-family="{POLICE}" font-weight="800" font-size="52" fill="url(#gt)">{val}</text>'
            f'<text y="36" font-family="{POLICE}" font-size="18" fill="#94a3b8">{lib}</text></g></g>'
        )
    css = "".join(f".b{i}{{animation:monte .8s {0.2 + i*0.25:.2f}s both}}" for i in range(len(stats)))
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="130" viewBox="0 0 1200 130">
  <defs><linearGradient id="gt" x1="0" x2="1"><stop offset="0" stop-color="#7dd3fc"/><stop offset="1" stop-color="#a78bfa"/></linearGradient></defs>
  <style>{css}@keyframes monte{{from{{opacity:0;transform:translateY(20px)}}}}</style>
  <rect width="1200" height="130" rx="16" fill="#0d1117" stroke="#30363d"/>
  {''.join(blocs)}
</svg>"""


ecrire("hero.svg", hero())
ecrire("divider.svg", separateur())
ecrire("terminal.svg", terminal())
carte("Kiroul", "Location de voitures entre particuliers|et agences : web + mobile, paiement en ligne.",
      ["Next.js", "Mobile", "Stripe"], "🚗", "#38bdf8", "#6366f1", "carte-kiroul.svg")
carte("Fitlyo", "Appli de sport : programmes et suivi,|les données restent sur le téléphone.",
      ["Mobile", "Offline", "Privacy"], "🏋️", "#34d399", "#06b6d4", "carte-fitlyo.svg")
carte("Reel Kit (MCP)", "Serveur MCP qui fabrique des Reels :|script, voix, avatar animé, sous-titres.",
      ["Python", "MCP", "IA"], "🎬", "#a78bfa", "#ec4899", "carte-reelkit.svg")
carte("NEXUS", "Plateforme multijoueur GTA V façon FiveM :|serveurs, ressources, authentification, lanceur.",
      ["C++", "Lua", "C#"], "🎮", "#f43f5e", "#f59e0b", "carte-nexus.svg", badge="EN DEV · PRIVÉ")
carte("Mods GTA V", "Scripts et mods : serveur coop RageCoop,|missions, véhicules, interfaces en jeu.",
      ["Lua", "C# / .NET", "OpenIV"], "🚓", "#22c55e", "#3b82f6", "carte-gta.svg")
carte("Dracora", "Serveur Minecraft Bedrock : plugins PHP,|IA des mobs, modèles 3D, bot Discord.",
      ["PHP", "Blockbench", "Discord"], "🐉", "#a855f7", "#22d3ee", "carte-dracora.svg")
carte("Minecraft Java", "Serveurs Java : plugins, maps PvP,|interfaces et économie en jeu.",
      ["Java", "Paper", "Maps"], "⛏️", "#84cc16", "#16a34a", "carte-minecraft-java.svg")
carte("Sites web", "Plus de 30 sites vitrines livrés :|restaurants, hôtels, artisans, commerces.",
      ["Next.js", "Tailwind", "SEO"], "🌐", "#0ea5e9", "#8b5cf6", "carte-sites.svg")
ecrire("defilant.svg", defilant(["TypeScript", "Next.js", "React Native", "Node.js", "PostgreSQL", "C++", "C# / .NET",
                                 "Lua", "PHP", "Java", "Python", "FiveM", "RageCoop", "PocketMine", "Paper",
                                 "Blockbench", "Discord.js", "Docker", "MCP", "IA"]))
ecrire("chiffres.svg", chiffres([("634", "pull requests fusionnées"), ("7", "dépôts contribués"),
                                  ("26", "PR open source acceptées"), ("30+", "sites et applis livrés")]))
print("ok", sorted(p.name for p in ASSETS.iterdir()))
