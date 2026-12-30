"""Socle commun : prix, calculs, charte graphique et navigateur de rendu."""
import json
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SORTIES = RACINE / "sorties"


def lire(nom):
    return json.loads((RACINE / "data" / nom).read_text(encoding="utf-8"))


PRIX, USAGES, SOURCES = lire("prix.json"), lire("usages.json"), lire("sources.json")


def p(cle):
    return PRIX[cle]["valeur"]


def u(cle):
    return USAGES[cle]["valeur"]


def nb(x, dec=0):
    """Nombre à la française : 1 234,50"""
    return f"{x:,.{dec}f}".replace(",", "\u202f").replace(".", ",")


def eur(x, dec=0):
    return nb(x, dec) + "\u00a0€"


def kwh_an(cle):
    """Coût annuel d'un appareil au prix courant de l'électricité."""
    return u(cle) * p("elec")


# ---------------------------------------------------------------- charte
VERT, ENCRE, BLANC, ROUGE = "#D3E03A", "#17201C", "#FFFFFF", "#D92B1F"
POLICE = (RACINE / "marque/polices/Archivo.ttf").as_uri()

CSS = f"""
@font-face{{font-family:Archivo;src:url('{POLICE}');font-weight:100 900;font-stretch:62% 125%}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Archivo,Arial;color:{ENCRE};width:1080px;overflow:hidden;-webkit-font-smoothing:antialiased}}
.page{{position:relative;width:1080px;padding:72px;display:flex;flex-direction:column;background:{BLANC};overflow:hidden}}
.vert{{background:{VERT}}}
.haut{{display:flex;justify-content:space-between;align-items:center;font-size:32px;font-weight:700;height:44px}}
h1{{font-stretch:70%;font-weight:850;line-height:.95;letter-spacing:-.012em;text-wrap:balance}}
h2{{font-stretch:74%;font-weight:820;font-size:112px;line-height:.96;letter-spacing:-.008em;margin-top:46px;text-wrap:balance}}
.corps{{flex:1;display:flex;flex-direction:column;justify-content:center;gap:34px;min-height:0}}
.corps p{{font-size:61px;line-height:1.24;font-weight:500;text-wrap:pretty}}
.note{{font-size:37px;line-height:1.35;font-weight:480;color:#4a5550;text-wrap:pretty}}
.cpt{{display:inline-flex;gap:8px;background:{ENCRE};padding:18px;border-radius:22px}}
.tb{{position:relative;overflow:hidden;border-radius:9px;background:linear-gradient(#050807,#323c37 32%,#3d4843 50%,#323c37 68%,#050807);color:#fff}}
.tb.r{{background:linear-gradient(#6b0f08,{ROUGE} 34%,#e53a2d 50%,{ROUGE} 66%,#6b0f08)}}
.tb i{{position:absolute;left:0;right:0;text-align:center;font-style:normal;font-weight:700;font-stretch:88%;font-variant-numeric:tabular-nums}}
.tb.z i{{color:#8d9892}}
.op{{display:flex;justify-content:space-between;align-items:baseline;gap:30px;font-size:46px;font-weight:520;padding:22px 0}}
.op b{{font-size:98px;font-stretch:78%;font-weight:780;white-space:nowrap;font-variant-numeric:tabular-nums}}
.trait{{height:7px;background:{ENCRE}}}
.bar{{display:grid;gap:7px}}
.bar>div:first-child{{display:flex;justify-content:space-between;font-size:44px;font-weight:600}}
.bar b{{font-weight:800;font-variant-numeric:tabular-nums}}
.bar s{{display:block;background:{ENCRE};border-radius:0 5px 5px 0}}
.bar.f s{{background:{ROUGE}}}
.li{{display:grid;grid-template-columns:var(--c,330px) 1fr;gap:40px;align-items:center;border-top:5px solid {ENCRE};padding:36px 0;font-size:50px;line-height:1.24;font-weight:500}}
.li b{{font-size:72px;line-height:1;font-stretch:74%;font-weight:830}}
.src{{font-size:29px;line-height:1.38;font-weight:500}}
"""

# Un seul compteur pour les images fixes et les vidéos : le dernier rouleau
# tourne en continu, les autres n'avancent qu'au passage de 9 à 0.
JS = """
function compteur(el,v,h){
  const n=el.dataset.n?+el.dataset.n:4;
  if(!el.children.length){
    for(let k=0;k<=n;k++){const d=document.createElement('div');d.className='tb'+(k==n?' r':'');
      d.style.cssText=`width:${h*.74}px;height:${h}px`;
      d.innerHTML=k==n?'<i>€</i>':'<i></i><i></i><i></i>';
      for(const i of d.children){i.style.fontSize=h*.86+'px';i.style.lineHeight=h+'px';i.style.height=h+'px'}
      el.append(d)}}
  for(let k=0;k<n;k++){
    const e=n-1-k,P=10**e,x=v/P,f=Math.floor(x+1e-9);
    const roule=e==0?x-f:Math.max(0,(v%P)-(P-1));
    const c=el.children[k].children,pas=h*.92;
    [f-1,f,f+1].forEach((q,j)=>{c[j].textContent=((q%10)+10)%10;c[j].style.top=((j-1-roule)*pas)+'px'});
    el.children[k].classList.toggle('z',v<P&&e>0);
  }
}
document.querySelectorAll('.cpt[data-v]').forEach(e=>compteur(e,+e.dataset.v,+e.dataset.h));
"""


def cpt(valeur, h=230, ident=""):
    if not 0 <= round(valeur) <= 9999:
        raise ValueError(f"{valeur} ne tient pas sur quatre rouleaux")
    return f'<div class="cpt" {ident} data-v="{round(valeur)}" data-h="{h}"></div>'


def document(corps, hauteur, js=JS):
    return (f'<!doctype html><meta charset="utf-8"><style>{CSS}.page{{height:{hauteur}px}}</style>'
            f'<body>{corps}<script>{js}</script>')


# ---------------------------------------------------------------- pictogrammes
E, V, W, R = ENCRE, VERT, BLANC, ROUGE
PICTOS = {
    "piece": f'<circle cx="104" cy="106" r="84" fill="{E}"/><circle cx="96" cy="96" r="84" fill="{W}" stroke="{E}" stroke-width="10"/><circle cx="96" cy="96" r="60" fill="none" stroke="{E}" stroke-width="5"/><text x="96" y="130" font-family="Archivo" font-weight="850" font-size="96" text-anchor="middle" fill="{E}">1</text>',
    "linge": f'<rect x="20" y="8" width="160" height="184" rx="12" fill="{W}" stroke="{E}" stroke-width="10"/><path d="M20 50h160" stroke="{E}" stroke-width="8"/><circle cx="50" cy="30" r="8" fill="{R}"/><rect x="100" y="24" width="56" height="12" fill="{E}"/><circle cx="100" cy="120" r="52" fill="{E}"/><path d="M62 128c18-20 32 14 50-4s20 2 27-4a40 40 0 0 1-77 8z" fill="{V}"/><path d="M70 98a38 38 0 0 1 30-17" stroke="{W}" stroke-width="7" fill="none" stroke-linecap="round"/>',
    "box": f'<path d="M52 118V22M148 118V22" stroke="{E}" stroke-width="13" stroke-linecap="round"/><rect x="8" y="104" width="184" height="66" rx="16" fill="{E}"/><circle cx="42" cy="137" r="9" fill="{R}"/><circle cx="74" cy="137" r="9" fill="{V}"/><circle cx="106" cy="137" r="9" fill="{V}"/><path d="M36 170v14M164 170v14" stroke="{E}" stroke-width="13"/>',
    "ecran": f'<rect x="6" y="22" width="188" height="126" rx="13" fill="{E}"/><rect x="20" y="36" width="160" height="98" fill="{W}"/><path d="M80 56l50 29-50 29z" fill="{R}"/><path d="M60 180h80M100 148v30" stroke="{E}" stroke-width="13" stroke-linecap="round"/>',
    "robinet": f'<path d="M8 62h84V38H66V20h72v18h-26v24h22c34 0 50 20 50 52h-38c0-14-6-18-20-18H8z" fill="{E}"/><path d="M165 128c12 18 19 28 19 40a19 19 0 0 1-38 0c0-12 7-22 19-40z" fill="{W}" stroke="{E}" stroke-width="8"/>',
    "douche": f'<path d="M34 194V44a34 34 0 0 1 68 0v14" fill="none" stroke="{E}" stroke-width="14"/><path d="M50 92a52 38 0 0 1 104 0z" fill="{E}"/><path d="M62 112l-8 28M102 112v28M142 112l8 28M78 154l-6 26M124 154l6 26" stroke="{W}" stroke-width="11" stroke-linecap="round"/>',
    "thermo": f'<path d="M74 108V34a26 26 0 0 1 52 0v74a46 46 0 1 1-52 0z" fill="{W}" stroke="{E}" stroke-width="11"/><circle cx="100" cy="145" r="27" fill="{R}"/><path d="M100 150V70" stroke="{R}" stroke-width="16" stroke-linecap="round"/><path d="M142 46h26M142 72h18M142 98h26" stroke="{E}" stroke-width="9"/>',
    "agenda": f'<rect x="14" y="26" width="172" height="162" rx="13" fill="{W}" stroke="{E}" stroke-width="10"/><path d="M14 40a14 14 0 0 1 14-14h144a14 14 0 0 1 14 14v34H14z" fill="{R}" stroke="{E}" stroke-width="10"/><path d="M58 10v34M142 10v34" stroke="{E}" stroke-width="13" stroke-linecap="round"/><g fill="{E}"><path d="M38 96h22v22H38zM72 96h22v22H72zM106 96h22v22h-22zM140 96h22v22h-22zM38 134h22v22H38zM72 134h22v22H72zM106 134h22v22h-22z"/></g>',
    "prise": f'<rect x="12" y="12" width="176" height="176" rx="26" fill="{W}" stroke="{E}" stroke-width="10"/><circle cx="100" cy="100" r="62" fill="{E}"/><circle cx="76" cy="106" r="11" fill="{V}"/><circle cx="124" cy="106" r="11" fill="{V}"/><circle cx="100" cy="66" r="8" fill="{W}"/>',
    "voiture": f'<path d="M6 138c0-26 10-34 32-38l22-40c5-9 11-12 21-12h50c10 0 16 4 22 12l22 38c14 4 19 12 19 26v24H6z" fill="{E}"/><path d="M64 96l16-28h20v28zM112 68h18l16 28h-34z" fill="{W}"/><circle cx="52" cy="150" r="24" fill="{W}" stroke="{E}" stroke-width="11"/><circle cx="152" cy="150" r="24" fill="{W}" stroke="{E}" stroke-width="11"/><path d="M184 112h10v14h-10z" fill="{R}"/>',
    "etiquette": f'<path d="M14 92L92 14h84a10 10 0 0 1 10 10v84l-78 78a12 12 0 0 1-17 0L14 109a12 12 0 0 1 0-17z" fill="{R}" stroke="{E}" stroke-width="10"/><circle cx="148" cy="52" r="14" fill="{W}" stroke="{E}" stroke-width="7"/><path d="M66 128l58-34" stroke="{W}" stroke-width="13" stroke-linecap="round"/><circle cx="76" cy="96" r="10" fill="{W}"/><circle cx="114" cy="128" r="10" fill="{W}"/>',
    "lune": f'<circle cx="100" cy="100" r="88" fill="{W}" stroke="{E}" stroke-width="11"/><path d="M100 100L100 12A88 88 0 0 1 176 144z" fill="{E}"/><path d="M100 46v54l40 23" stroke="{R}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    "tirelire": f'<path d="M38 96c0-34 30-56 70-56 10 0 20 2 28 5l24-15v34c8 8 13 16 15 26h17v36h-20c-5 12-13 20-22 26v28h-28v-18H84v18H56v-30c-11-9-18-26-18-54z" fill="{W}" stroke="{E}" stroke-width="10" stroke-linejoin="round"/><path d="M38 104C18 104 8 96 10 82" fill="none" stroke="{E}" stroke-width="9" stroke-linecap="round"/><circle cx="144" cy="88" r="8" fill="{E}"/><path d="M84 62h36" stroke="{E}" stroke-width="10" stroke-linecap="round"/><circle cx="102" cy="26" r="20" fill="{R}" stroke="{E}" stroke-width="7"/>',
    "tasse": f'<path d="M146 92h14a26 26 0 0 1 0 52h-18" fill="none" stroke="{E}" stroke-width="13"/><path d="M24 76h126v44c0 32-20 50-46 50H70c-26 0-46-18-46-50z" fill="{W}" stroke="{E}" stroke-width="10"/><path d="M33 88h108v22H33z" fill="{E}"/><path d="M10 188h154" stroke="{E}" stroke-width="13" stroke-linecap="round"/><path d="M62 56c-12-14 12-22 0-40M104 56c-12-14 12-22 0-40" fill="none" stroke="{R}" stroke-width="10" stroke-linecap="round"/>',
    "bouteille": f'<path d="M80 34h40v22c0 14 26 20 26 48v76a13 13 0 0 1-13 13H67a13 13 0 0 1-13-13v-76c0-28 26-34 26-48z" fill="{W}" stroke="{E}" stroke-width="10"/><rect x="74" y="6" width="52" height="28" rx="5" fill="{R}" stroke="{E}" stroke-width="8"/><path d="M59 104h82v44H59z" fill="{E}"/><path d="M68 128c12-12 20 10 32 0s20-10 32 0" fill="none" stroke="{V}" stroke-width="9" stroke-linecap="round"/>',
    "haltere": f'<path d="M60 100h80" stroke="{E}" stroke-width="18"/><rect x="34" y="42" width="30" height="116" rx="8" fill="{E}"/><rect x="136" y="42" width="30" height="116" rx="8" fill="{E}"/><rect x="8" y="64" width="26" height="72" rx="7" fill="{R}" stroke="{E}" stroke-width="8"/><rect x="166" y="64" width="26" height="72" rx="7" fill="{R}" stroke="{E}" stroke-width="8"/>',
    "coeur": f'<path d="M100 184C40 138 12 106 12 68a44 44 0 0 1 88-14 44 44 0 0 1 88 14c0 38-28 70-88 116z" fill="{R}" stroke="{E}" stroke-width="11" stroke-linejoin="round"/><path d="M42 70a20 20 0 0 1 18-20" stroke="{W}" stroke-width="10" fill="none" stroke-linecap="round"/>',
    "mobile": f'<rect x="48" y="6" width="104" height="188" rx="18" fill="{E}"/><rect x="60" y="28" width="80" height="136" fill="{W}"/><circle cx="100" cy="179" r="7" fill="{W}"/><rect x="76" y="78" width="44" height="26" rx="4" fill="none" stroke="{E}" stroke-width="7"/><path d="M126 86v10" stroke="{E}" stroke-width="7"/><rect x="82" y="84" width="12" height="14" fill="{R}"/>',
    "sac": f'<path d="M70 56V42a30 30 0 0 1 60 0v14" fill="none" stroke="{E}" stroke-width="12"/><path d="M28 56h144l12 134H16z" fill="{W}" stroke="{E}" stroke-width="10" stroke-linejoin="round"/><path d="M78 92v26a14 14 0 0 0 28 0V92M92 92v74" fill="none" stroke="{E}" stroke-width="9" stroke-linecap="round"/><path d="M132 92v74M132 92c-16 8-16 36 0 42" fill="none" stroke="{R}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
    "pomme": f'<path d="M50 44c16-14 34-10 50 2 16-12 34-16 50-2 10 10 2 22-10 28-30 16-30 40 0 56 14 8 18 22 8 34-14 16-32 14-48 4-16 10-34 12-48-4-10-12-6-26 8-34 30-16 30-40 0-56-12-6-20-18-10-28z" fill="{W}" stroke="{E}" stroke-width="10" stroke-linejoin="round"/><path d="M50 44c16-14 34-10 50 2 16-12 34-16 50-2 10 10 2 22-10 28H60c-12-6-20-18-10-28zM60 128h80c14 8 18 22 8 34-14 16-32 14-48 4-16 10-34 12-48-4-10-12-6-26 8-34z" fill="{R}" stroke="{E}" stroke-width="10" stroke-linejoin="round"/><path d="M100 46c0-14 4-26 14-36" fill="none" stroke="{E}" stroke-width="12" stroke-linecap="round"/><ellipse cx="91" cy="100" rx="5" ry="10" fill="{E}"/><ellipse cx="109" cy="100" rx="5" ry="10" fill="{E}"/>',
    "patte": f'<path d="M100 96c30 0 58 34 58 62 0 20-16 30-32 26-10-3-16-5-26-5s-16 2-26 5c-16 4-32-6-32-26 0-28 28-62 58-62z" fill="{E}"/><ellipse cx="30" cy="92" rx="19" ry="26" fill="{E}"/><ellipse cx="74" cy="48" rx="20" ry="29" fill="{E}"/><ellipse cx="126" cy="48" rx="20" ry="29" fill="{E}"/><ellipse cx="170" cy="92" rx="19" ry="26" fill="{E}"/><circle cx="100" cy="146" r="15" fill="{R}"/>',
    "gamelle": f'<path d="M62 50V34h76v16" fill="none" stroke="{E}" stroke-width="12" stroke-linejoin="round"/><rect x="12" y="50" width="176" height="36" rx="9" fill="{R}" stroke="{E}" stroke-width="10"/><path d="M20 86h160l-9 90a12 12 0 0 1-12 11H41a12 12 0 0 1-12-11z" fill="{W}" stroke="{E}" stroke-width="10"/><path d="M72 108v26a12 12 0 0 0 24 0v-26M84 108v60M126 168v-60c-14 8-14 30 0 34" fill="none" stroke="{E}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
    "poisson": f'<rect x="8" y="22" width="184" height="156" rx="11" fill="{W}" stroke="{E}" stroke-width="11"/><path d="M14 62h172v110H14z" fill="{E}"/><path d="M56 116c22-30 60-30 80 0-20 30-58 30-80 0z" fill="{V}"/><path d="M62 116L34 94v44z" fill="{V}"/><circle cx="116" cy="108" r="6" fill="{E}"/><circle cx="154" cy="86" r="7" fill="{W}"/><circle cx="164" cy="70" r="5" fill="{W}"/>',
}


def picto(nom, taille):
    return f'<svg viewBox="0 0 200 200" width="{taille}" height="{taille}">{PICTOS[nom]}</svg>'


class Rendu:
    """Ouvre Edge ou Chrome, déjà installés, sans téléchargement."""

    def __init__(self, hauteur):
        self.h = hauteur

    def __enter__(self):
        from playwright.sync_api import sync_playwright
        self.pw = sync_playwright().start()
        for canal in ("msedge", "chrome"):
            try:
                self.nav = self.pw.chromium.launch(channel=canal, args=["--allow-file-access-from-files"])
                break
            except Exception as err:  # navigateur absent : on essaie l'autre
                echec = err
        else:
            self.pw.stop()
            raise echec
        self.page = self.nav.new_page(viewport={"width": 1080, "height": self.h})
        return self

    def __exit__(self, *_):
        self.nav.close()
        self.pw.stop()

    def charger(self, html):
        tmp = SORTIES / f"_rendu_{id(self)}.html"
        tmp.write_text(html, encoding="utf-8")
        self.page.goto(tmp.as_uri())
        self.page.evaluate("document.fonts.ready")
        tmp.unlink()

    def debords(self):
        """Textes qui sortent de la page ou se chevauchent verticalement."""
        return self.page.evaluate("""()=>{const o=[];const P=document.querySelector('.page').getBoundingClientRect();
          for(const e of document.querySelectorAll('.page *:not(.cpt *):not(svg *)')){const r=e.getBoundingClientRect();
            if(r.width&&(r.right>P.right-30||r.left<30||r.bottom>P.bottom-20))o.push(e.className+' '+(e.textContent||'').slice(0,40))}
          const c=document.querySelector('.corps');if(c&&c.scrollHeight>c.clientHeight+2)o.push('corps trop haut');
          return o}""")

    def jpeg(self, chemin, qualite=93):
        self.page.screenshot(path=str(chemin), type="jpeg", quality=qualite)
