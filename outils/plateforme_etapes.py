# -*- coding: utf-8 -*-
"""Recopie les étapes du site (docs/niveau-N.html) dans plateforme/mcs-fondements-niveau-N, au format de l'app.

    python3 build.py
    python3 outils/plateforme_etapes.py              écrit les étapes nouvelles ou modifiées
    python3 outils/plateforme_etapes.py --controle   dit ce qui change, sans écrire

Les clés déjà publiées ne sont jamais retirées ni renommées : la progression des élèves y est accrochée.
"""
import os
import re
import sys

RACINE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(RACINE, "contenu"))
import registre as R  # noqa: E402

SITE = "https://alsenytech.github.io/fondements-maths-mcs/"
SECTION = re.compile(r'<section class="lesson" id="([^"]+)".*?<div class="lbody">(.*?)</div></section>', re.S)
COUVERTURE = {5: ("2³²", "#3d4fa8")}


def convertir(corps, page, cle):
    """Même conversion que celle des étapes déjà en ligne (voir arith-bezout)."""
    # l'app n'exécute pas Python : on montre le code de départ et on renvoie à l'atelier du site
    def atelier(m):
        return ('<div class="code tex2jax_ignore"><div class="code-h"><p class="lab">Code de départ</p>'
                '<span class="code-lang ">python</span></div><pre>%s</pre></div>'
                '<p><a href="%s%s#%s">Ouvrir l\'atelier interactif sur le site</a> : ton code y est exécuté et testé.</p>'
                % (m.group(1), SITE, page, cle))
    corps = re.sub(r'<textarea[^>]*>(.*?)</textarea>', atelier, corps, flags=re.S)
    corps = re.sub(r'<div class="atelier-b"><button type="button" class="btn ghost at-executer">.*?</div>'
                   r'<div class="atelier-res" hidden></div>', "", corps, flags=re.S)
    corps = corps.replace('<details class="atelier-corrige tex2jax_ignore" hidden>',
                          '<details class="atelier-corrige tex2jax_ignore">')

    def sage(m):
        return ('<div class="code tex2jax_ignore"><div class="code-h"><p class="lab">Cellule SageMath</p>'
                '<span class="code-lang sage">sagemath</span></div><pre>%s</pre></div>' % m.group(1))
    corps = re.sub(r'<div class="sage-cellule tex2jax_ignore" hidden><script type="text/x-sage">(.*?)</script></div>'
                   r'<div class="atelier-b">.*?</div>', sage, corps, flags=re.S)
    corps = re.sub(r'<script\b.*?</script>', "", corps, flags=re.S)
    corps = re.sub(r'<form class="', '<div data-composant="formulaire" class="', corps).replace("</form>", "</div>")
    corps = re.sub(r'<input type="radio" ([^>]*)>', r'<span data-composant="champ" data-type="radio" \1></span>', corps)
    corps = re.sub(r'<button type="button" ', '<span role="button" data-composant="bouton" ', corps)
    corps = re.sub(r'<button ', '<span role="button" data-composant="bouton" ', corps).replace("</button>", "</span>")
    corps = re.sub(r'(src|href)="(videos|code)/', r'\1="%s\2/' % SITE, corps)
    corps = re.sub(r'href="(niveau-\d\.html)', r'href="%s\1' % SITE, corps)
    corps = corps.replace('href="#', 'href="%s%s#' % (SITE, page))
    return corps.replace("<video controls", '<video crossorigin="anonymous" controls')


def cle_partie(titre):
    import unicodedata
    t = unicodedata.normalize("NFKD", titre.lower().replace("’", "'")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def registre_plateforme(niv, anciennes):
    lignes = ["from moteur.registre import Etape as E, Partie", "", "PARTIES = [",
              "    Partie(1, 'Bienvenue', \"\", [",
              "        E('depart', 'Ce niveau en bref', None, \"\", statut=\"publie\", acces='public'),",
              "    ], cle='introduction'),"]
    for i, m in enumerate(niv.modules, 2):
        lignes.append("    Partie(%d, %r, \"\", [" % (i, m.titre))
        lignes += ["        E(%r, %r, %d, \"\", statut=\"publie\", acces='inscrit')," % (n.id, n.titre, n.duree)
                   for n in m.noeuds]
        lignes.append("    ], cle=%r)," % anciennes.get(m.titre, cle_partie(m.titre)))
    return "\n".join(lignes + ["]", ""])


def ecrire(chemin, texte, controle, bilan):
    ancien = open(chemin, encoding="utf-8").read() if os.path.exists(chemin) else None
    if ancien is not None and ancien.strip() == texte.strip():
        return
    bilan.append(("nouveau" if ancien is None else "modifié", os.path.relpath(chemin, RACINE)))
    if not controle:
        os.makedirs(os.path.dirname(chemin), exist_ok=True)
        open(chemin, "w", encoding="utf-8").write(texte.rstrip("\n") + "\n")


def main():
    controle, bilan = "--controle" in sys.argv, []
    for niv in R.NIVEAUX:
        slug = "mcs-fondements-niveau-%d" % niv.num
        d = os.path.join(RACINE, "plateforme", slug)
        page = open(os.path.join(RACINE, "docs", niv.fichier), encoding="utf-8").read()
        sections = dict(SECTION.findall(page))
        partie = {n.id: i for i, m in enumerate(niv.modules, 2) for n in m.noeuds}
        cles = ["depart"] + list(partie)
        assert set(cles) == set(sections), slug
        for cle, corps in sections.items():
            if cle == "depart":     # les liens du sommaire restent dans le parcours
                corps = re.sub(r'href="#([a-z0-9-]+)"', lambda m: 'href="module-%d.html#%s"'
                               % (partie[m.group(1)], m.group(1)), corps)
            ecrire(os.path.join(d, "contenu", "etapes", cle + ".html"),
                   convertir(corps, niv.fichier, cle), controle, bilan)
        reg = os.path.join(d, "contenu", "registre.py")
        anciennes = {}
        if os.path.exists(reg):
            for titre, cle in re.findall(r"Partie\(\d+, (?:'|\")(.*?)(?:'|\"), .*?cle='([^']+)'\)",
                                         open(reg, encoding="utf-8").read(), re.S):
                anciennes[titre] = cle
        ecrire(reg, registre_plateforme(niv, anciennes), controle, bilan)
        verrou = os.path.join(d, "cles.lock")
        deja = open(verrou, encoding="utf-8").read().split() if os.path.exists(verrou) else []
        assert set(deja) <= set(cles), "clé publiée disparue : %s" % (set(deja) - set(cles))
        ecrire(verrou, "\n".join(sorted(cles)), controle, bilan)
        if not os.path.exists(os.path.join(d, "parcours.toml")):
            modele = os.path.join(RACINE, "plateforme", "mcs-fondements-niveau-1")
            t = open(os.path.join(modele, "parcours.toml"), encoding="utf-8").read()
            t = re.sub(r"^#.*\n", "", t, flags=re.M)
            titre = "Fondements MCS — Niveau %d : %s" % (niv.num, niv.titre)
            t = re.sub(r'^(titre|titre_long) = ".*"', lambda m: '%s = "%s"' % (m.group(1), titre), t, flags=re.M)
            t = t.replace("mcs-fondements-niveau-1", slug)
            symbole, couleur = COUVERTURE[niv.num]
            t = re.sub(r'couverture_symbole = ".*"', 'couverture_symbole = "%s"' % symbole, t)
            t = re.sub(r'couverture_couleur = ".*"', 'couverture_couleur = "%s"' % couleur, t)
            ecrire(os.path.join(d, "parcours.toml"), t, controle, bilan)
            ecrire(os.path.join(d, "contenu", "cours.py"),
                   open(os.path.join(modele, "contenu", "cours.py"), encoding="utf-8").read(), controle, bilan)
    for etat, f in bilan:
        print("%-8s %s" % (etat, f))
    print("%d fichier(s) %s" % (len(bilan), "à écrire" if controle else "écrits"))


if __name__ == "__main__":
    main()
