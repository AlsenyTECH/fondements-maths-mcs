# -*- coding: utf-8 -*-
"""Nœud « arith-residus » au gabarit en quatre temps.

Tous les énoncés et tous les nombres sont vérifiés par outils/verifier_residus.py.
"""

from briques import (retenir, prof, noeud, qcm, preuve, exercice, a_toi, a_retenir, atelier,
                     sage_atelier, code_fichier, video_attente)

_ENTREE = qcm("entree", [
    (r"Combien y a-t-il de carrés non nuls modulo \(13\) ?",
     [r"\(4\)", r"\(6\)", r"\(7\)", r"\(12\)"], 1,
     r"Ce sont \(1,3,4,9,10,12\). En général, il y en a \(\frac{p-1}{2}\) : \(x\) et \(-x\) ont le même carré."),
    (r"Que vaut \(\legendre{3}{53}\) ?",
     [r"\(-1\)", r"\(0\)", r"\(1\)", r"\(3\)"], 0,
     r"\(53\equiv1\pmod4\), donc \(\legendre{3}{53}=\legendre{53}{3}=\legendre{2}{3}=-1\)."),
    (r"Pour \(p\) premier impair, que vaut \(\sum_{x=1}^{p-1}\legendre{x}{p}\) ?",
     [r"\(1\)", r"\(p-1\)", r"\(0\)", r"Cela dépend de \(p\)"], 2,
     r"Il y a autant de carrés que de non-carrés parmi \(1,\dots,p-1\) : les \(+1\) et les \(-1\) se compensent."),
])

_COMPRENDRE = r"""
<h3>Le problème</h3>
<p class="lead">On te donne \(p=101\) et on te demande : l'équation \(x^2\equiv14\pmod{101}\)
a-t-elle une solution ? On peut essayer les 100 valeurs de \(x\). Avec un \(p\) de 600 chiffres,
c'est impossible. Pourtant la réponse s'obtient en quelques lignes, <strong>sans jamais trouver
\(x\)</strong>. Savoir <em>si</em> un carré existe et savoir <em>le trouver</em> sont deux questions
différentes, et cet écart fabrique des cryptosystèmes.</p>

<h3>Regarder les carrés modulo 13</h3>
<div class="table-wrap"><table>
<thead><tr><th>\(x\)</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th>
<th>8</th><th>9</th><th>10</th><th>11</th><th>12</th></tr></thead>
<tbody><tr><td>\(x^2\bmod13\)</td><td>1</td><td>4</td><td>9</td><td>3</td><td>12</td><td>10</td>
<td>10</td><td>12</td><td>3</td><td>9</td><td>4</td><td>1</td></tr></tbody></table></div>
<p>La ligne se lit dans les deux sens : \(x\) et \(13-x\equiv-x\) ont le même carré. Chaque carré est
donc atteint exactement deux fois. Il reste 6 carrés, \(1,3,4,9,10,12\), et 6 non-carrés,
\(2,5,6,7,8,11\).</p>

""" + retenir("Définition — symbole de Legendre", r"""
<p>Soit \(p\) un premier impair et \(a\in\Z\).</p>
\[\legendre{a}{p}=\begin{cases}
0 & \text{si } p\mid a,\\
+1 & \text{si } a \text{ est un carré non nul modulo } p,\\
-1 & \text{sinon.}
\end{cases}\]
<p>Un carré non nul s'appelle aussi un <strong>résidu quadratique</strong>.</p>
""") + r"""
<p>Pourquoi choisir \(+1\) et \(-1\), plutôt que « oui » et « non » ? Parce qu'alors les symboles se
<em>multiplient</em> et s'<em>additionnent</em>. Tout le nœud exploite ces deux opérations.</p>

<h3>Premier outil : une puissance qui répond à la question</h3>
<p>Prenons \(a\) non nul modulo \(p\) et regardons \(t=a^{(p-1)/2}\). Son carré est \(a^{p-1}\), qui vaut 1
d'après Fermat. Donc \(t=\pm1\). Le critère d'Euler dit que ce signe est justement la réponse.</p>
""" + retenir("Critère d'Euler", r"""
<p>Pour \(p\) premier impair et \(a\in\Z\) : \(\ \legendre{a}{p}\equiv a^{\frac{p-1}{2}}\pmod p.\)</p>
<p>Conséquences : \(\ \legendre{ab}{p}=\legendre{a}{p}\legendre{b}{p}\ \) et
\(\ \legendre{-1}{p}=(-1)^{\frac{p-1}{2}}\), qui vaut \(1\) si \(p\equiv1\pmod4\) et \(-1\) si
\(p\equiv3\pmod4\).</p>
""") + r"""

<h3>Deuxième outil : renverser le symbole</h3>
""" + retenir("Loi de réciprocité quadratique", r"""
<p>Pour \(p\neq q\) premiers impairs :</p>
\[\legendre{p}{q}\legendre{q}{p}=(-1)^{\frac{p-1}{2}\cdot\frac{q-1}{2}},
\qquad\text{et}\qquad \legendre{2}{p}=\begin{cases}1&\text{si }p\equiv\pm1\pmod8,\\
-1&\text{si }p\equiv\pm3\pmod8.\end{cases}\]
""") + r"""
<p>En clair : \(\legendre{p}{q}=\legendre{q}{p}\), <strong>sauf</strong> si \(p\) et \(q\) valent tous
les deux 3 modulo 4, auquel cas le signe change. Après avoir renversé, on réduit modulo le nouveau
dénominateur : les nombres fondent, comme dans l'algorithme d'Euclide.</p>

<h3>Le problème de départ, résolu</h3>
<p>On écrit \(14=2\times7\), donc \(\legendre{14}{101}=\legendre{2}{101}\legendre{7}{101}\).</p>
<p>\(101=12\times8+5\), donc \(101\equiv5\equiv-3\pmod8\) et \(\legendre{2}{101}=-1\).</p>
<p>\(101\equiv1\pmod4\) : on renverse sans changer le signe,
\(\legendre{7}{101}=\legendre{101}{7}=\legendre{3}{7}\).</p>
<p>\(3\) et \(7\) valent tous deux 3 modulo 4 : on renverse en changeant le signe,
\(\legendre{3}{7}=-\legendre{7}{3}=-\legendre{1}{3}=-1\).</p>
<p>Conclusion : \(\legendre{14}{101}=(-1)\times(-1)=1\). L'équation a des solutions, et on ne sait
toujours pas lesquelles.</p>

<h3>Troisième outil : compter avec des symboles</h3>
<p>Le nombre de solutions de \(x^2\equiv a\pmod p\) est \(1+\legendre{a}{p}\) : cela donne 2 pour un
carré non nul, 1 pour \(a\equiv0\), 0 sinon. De même, pour \(a\) non nul modulo \(p\), la quantité
\(\frac12\left(1+\legendre{a}{p}\right)\) vaut 1 si \(a\) est un carré et 0 sinon.</p>
<p>C'est une <strong>fonction indicatrice</strong>. Elle transforme une question d'existence en un
calcul de somme : pour savoir si un objet existe, on compte combien il y en a, et on montre que le
total n'est pas nul. Au temps 2, tu démontreras ainsi que, dès que \(p\ge7\), il existe toujours deux
carrés <em>consécutifs</em> modulo \(p\).</p>

<h3>Le symbole de Jacobi, et son piège</h3>
""" + retenir("Définition — symbole de Jacobi", r"""
<p>Si \(n=p_1p_2\cdots p_r\) est impair (premiers non forcément distincts), on pose
\(\ \legendre{a}{n}=\legendre{a}{p_1}\legendre{a}{p_2}\cdots\legendre{a}{p_r}.\)</p>
<p>Il vérifie les mêmes règles de calcul que Legendre. On peut donc le calculer <strong>sans connaître
la factorisation de \(n\)</strong>.</p>
""") + prof(r"""
<p>Si \(\legendre{a}{n}=-1\), alors \(a\) n'est pas un carré modulo \(n\). Mais
\(\legendre{a}{n}=1\) <strong>ne prouve rien</strong>. Exemple :
\(\legendre{2}{15}=\legendre{2}{3}\legendre{2}{5}=(-1)(-1)=1\), et pourtant 2 n'est pas un carré
modulo 15, puisqu'il ne l'est déjà pas modulo 3.</p>
""", "Le piège") + r"""
<p>Ce défaut est une chance pour la cryptographie. Quand \(n=pq\), celui qui connaît \(p\) et \(q\)
distingue les vrais carrés des faux ; pour les autres, on ne connaît aucune méthode efficace. C'est
l'hypothèse du chiffrement de Goldwasser-Micali, que tu dérouleras à l'exercice 6.</p>
"""

_DEMONTRER = r"""
<p class="lead">Six énoncés, dans l'ordre où ils s'appuient les uns sur les autres. Lis l'idée, remplis
le squelette sur ta feuille, puis compare.</p>
""" + preuve(
"1. Critère d'Euler",
r"""<p>Pour \(p\) premier impair et \(p\nmid a\) : \(\legendre{a}{p}\equiv a^{(p-1)/2}\pmod p\).
Il y a exactement \(\frac{p-1}{2}\) carrés non nuls modulo \(p\).</p>""",
r"""Les carrés sont tous racines de \(X^{(p-1)/2}-1\), et ils sont assez nombreux pour être
<em>toutes</em> ses racines.""",
[r"Compter les carrés non nuls : quand a-t-on \(x^2\equiv y^2\) ?",
 r"Montrer qu'un polynôme non nul de degré \(m\) a au plus \(m\) racines dans \(\Fp\).",
 r"Vérifier que tout carré non nul est racine de \(X^{(p-1)/2}-1\).",
 r"Conclure pour les non-carrés, sachant que \(a^{(p-1)/2}\equiv\pm1\)."],
r"""
<p>Posons \(m=\frac{p-1}{2}\) et calculons dans le corps \(\Fp\).</p>
<p><strong>Nombre de carrés.</strong> \(x^2=y^2\) équivaut à \((x-y)(x+y)=0\), donc à \(x=\pm y\) car
\(\Fp\) est un corps. Pour \(x\neq0\), on a \(x\neq-x\) puisque \(p\) est impair. Chaque carré non nul
provient donc d'exactement deux valeurs, et il y a \(\frac{p-1}{2}=m\) carrés non nuls.</p>
<p><strong>Nombre de racines.</strong> Par récurrence sur le degré \(m\). Un polynôme constant non nul
n'a pas de racine. Si \(P\) est de degré \(m\ge1\) et a une racine \(r\), la division euclidienne par
\(X-r\) donne \(P=(X-r)Q\) avec \(\deg Q=m-1\). Une racine \(s\neq r\) vérifie \((s-r)Q(s)=0\), donc
\(Q(s)=0\) : il y en a au plus \(m-1\). Au total, au plus \(m\) racines.</p>
<p><strong>Les carrés sont racines de \(X^m-1\).</strong> Si \(a=b^2\) avec \(b\neq0\), alors
\(a^m=b^{2m}=b^{p-1}=1\) par Fermat.</p>
<p><strong>Conclusion.</strong> Les \(m\) carrés sont donc <em>toutes</em> les racines de \(X^m-1\). Si
\(a\) n'est pas un carré, \(a^m\neq1\). Or \((a^m)^2=a^{p-1}=1\) donne \(a^m=\pm1\). Donc
\(a^m=-1=\legendre{a}{p}\).</p>
<p><strong>Conséquences.</strong> \((ab)^m=a^mb^m\) donne la multiplicativité modulo \(p\) ; les deux
membres valent \(0\) ou \(\pm1\) et \(p>2\), donc l'égalité a lieu dans \(\Z\). Avec \(a=-1\), on obtient
\(\legendre{-1}{p}=(-1)^m\).</p>
""") + preuve(
"2. Deux sommes de symboles",
r"""<p>Pour \(p\) premier impair :
\(\ \displaystyle\sum_{x=1}^{p-1}\legendre{x}{p}=0\ \) et
\(\ \displaystyle\sum_{x=1}^{p-1}\legendre{x(x+1)}{p}=-1.\)</p>""",
r"""Pour la seconde, mettre \(x^2\) en facteur : un carré ne change pas le symbole, et il ne reste
qu'une somme du premier type.""",
[r"Première somme : combien de \(+1\) et de \(-1\) ?",
 r"Écrire \(x(x+1)=x^2(1+x^{-1})\) et simplifier le symbole.",
 r"Quand \(x\) parcourt \(\Fp^{\times}\), que parcourt \(x^{-1}\) ? Et \(1+x^{-1}\) ?",
 r"Se ramener à la première somme en repérant le terme qui manque."],
r"""
<p><strong>Première somme.</strong> D'après la preuve 1, il y a \(\frac{p-1}{2}\) carrés et autant de
non-carrés parmi \(1,\dots,p-1\). La somme vaut \(\frac{p-1}{2}-\frac{p-1}{2}=0\).</p>
<p><strong>Seconde somme.</strong> Pour \(x\neq0\), notons \(x^{-1}\) son inverse modulo \(p\). Alors
\(x(x+1)=x^2(1+x^{-1})\), et comme \(\legendre{x^2}{p}=1\) :</p>
\[\legendre{x(x+1)}{p}=\legendre{1+x^{-1}}{p}.\]
<p>L'application \(x\mapsto x^{-1}\) est une bijection de \(\Fp^{\times}\) sur lui-même. Donc
\(v=1+x^{-1}\) prend une fois chaque valeur de \(\Fp\), sauf \(v=1\). Par conséquent</p>
\[\sum_{x=1}^{p-1}\legendre{x(x+1)}{p}=\sum_{v\in\Fp}\legendre{v}{p}-\legendre{1}{p}=0-1=-1.\]
<p>(Le terme \(v=0\) vaut 0 : l'inclure ne change rien.)</p>
""") + preuve(
"3. Deux carrés consécutifs",
r"""<p>Soit \(p\) un premier impair. Le nombre \(N\) d'entiers \(x\in\{1,\dots,p-2\}\) tels que \(x\) et
\(x+1\) soient tous deux des carrés modulo \(p\) est</p>
\[N=\frac{1}{4}\left(p-4-\legendre{-1}{p}\right).\]
<p>En particulier, il existe un tel \(x\) dès que \(p\ge7\).</p>""",
r"""Remplacer « être un carré » par la fonction indicatrice, développer le produit, et reconnaître les
sommes de la preuve 2.""",
[r"Écrire \(N\) comme une somme de produits de deux indicatrices.",
 r"Développer : quatre sommes apparaissent. Calculer celle des \(1\).",
 r"Calculer les trois autres. Attention : \(x\) s'arrête à \(p-2\), quel terme manque ?",
 r"Vérifier que \(N>0\) selon que \(p\equiv1\) ou \(3\) modulo 4."],
r"""
<p>Pour \(1\le x\le p-2\), ni \(x\) ni \(x+1\) n'est divisible par \(p\). Donc</p>
\[4N=\sum_{x=1}^{p-2}\left(1+\legendre{x}{p}\right)\left(1+\legendre{x+1}{p}\right)=S_1+S_2+S_3+S_4,\]
<p>avec \(S_1=\sum1\), \(S_2=\sum\legendre{x}{p}\), \(S_3=\sum\legendre{x+1}{p}\) et
\(S_4=\sum\legendre{x(x+1)}{p}\), les sommes allant de \(1\) à \(p-2\).</p>
<p>\(S_1=p-2\).</p>
<p>\(S_2\) : à la somme complète, nulle, il manque le terme \(x=p-1\equiv-1\). Donc
\(S_2=-\legendre{-1}{p}\).</p>
<p>\(S_3\) : \(y=x+1\) va de \(2\) à \(p-1\) ; il manque le terme \(y=1\). Donc \(S_3=-1\).</p>
<p>\(S_4\) : dans la preuve 2, le terme \(x=p-1\) est nul. Donc \(S_4=-1\).</p>
<p>Total : \(4N=p-2-\legendre{-1}{p}-1-1=p-4-\legendre{-1}{p}\).</p>
<p><strong>Positivité.</strong> Si \(p\equiv1\pmod4\) et \(p\ge7\), alors \(p\ge13\) et
\(4N=p-5\ge8\). Si \(p\equiv3\pmod4\) et \(p\ge7\), alors \(4N=p-3\ge4\). Dans les deux cas
\(N\ge1\).</p>
""") + prof(r"""
<p>Garde cette méthode : <strong>indicatrice, développement, sommes connues</strong>. Elle sert à
compter les points d'une courbe elliptique et à mesurer un biais en cryptanalyse. Contrôle au passage :
pour \(p=7\), les carrés sont \(1,2,4\), et la seule paire est \((1,2)\) ; la formule donne bien
\(\frac{7-4+1}{4}=1\).</p>
""", "La méthode à retenir") + video_attente("la loi de réciprocité, en comptant des points") + preuve(
"4. Un symbole lu dans une somme de parties entières",
r"""<p>Soit \(p\) premier impair, \(q\) un entier non divisible par \(p\), et
\(A=\{2,4,\dots,p-1\}\) l'ensemble des entiers pairs entre 2 et \(p-1\). Alors</p>
\[\legendre{q}{p}=(-1)^{\sum_{a\in A}\left\lfloor \frac{qa}{p}\right\rfloor}.\]""",
r"""Multiplier tous les éléments de \(A\) par \(q\) redonne \(A\), à des signes près. Le produit de ces
signes est \(q^{(p-1)/2}\), c'est-à-dire le symbole.""",
[r"Noter \(r_a\) le reste de \(qa\) modulo \(p\). Montrer que \((-1)^{r_a}r_a\) est congru à un élément de \(A\).",
 r"Montrer que deux éléments \(a\neq b\) de \(A\) ne donnent jamais la même valeur.",
 r"Faire le produit sur \(A\) et simplifier, puis utiliser Euler.",
 r"Comparer la parité de \(r_a\) et celle de \(\lfloor qa/p\rfloor\)."],
r"""
<p>Pour \(a\in A\), soit \(r_a\in\{1,\dots,p-1\}\) le reste de \(qa\) modulo \(p\).</p>
<p><strong>On retombe dans \(A\).</strong> Soit \(s_a\) l'entier de \(\{1,\dots,p-1\}\) congru à
\((-1)^{r_a}r_a\). Si \(r_a\) est pair, \(s_a=r_a\) est pair. Si \(r_a\) est impair, \(s_a=p-r_a\) est
pair, car \(p\) est impair. Donc \(s_a\in A\).</p>
<p><strong>Sans répétition.</strong> Si \(s_a=s_b\), alors \(qa\equiv\pm qb\), donc \(a\equiv\pm b\pmod p\)
puisque \(p\nmid q\). Si \(a\equiv-b\), alors \(p\) divise \(a+b\), qui est <em>pair</em> et compris
entre 4 et \(2p-2\). Le seul multiple de \(p\) dans cet intervalle est \(p\), qui est impair : impossible.
Donc \(a\equiv b\), et \(a=b\). Ainsi \(a\mapsto s_a\) est une bijection de \(A\) sur \(A\).</p>
<p><strong>Le produit.</strong> Soit \(\Pi=\prod_{a\in A}a\), non divisible par \(p\). D'une part
\(\prod r_a\equiv\prod qa=q^{(p-1)/2}\,\Pi\). D'autre part \(\Pi=\prod s_a\equiv(-1)^{\sum r_a}\prod r_a\).
Donc \(\Pi\equiv(-1)^{\sum r_a}q^{(p-1)/2}\,\Pi\), et en simplifiant par \(\Pi\) :</p>
\[\legendre{q}{p}\equiv q^{\frac{p-1}{2}}\equiv(-1)^{\sum_{a\in A}r_a}\pmod p.\]
<p>Les deux membres valent \(\pm1\) et \(p>2\) : ils sont égaux.</p>
<p><strong>La parité.</strong> \(qa=p\lfloor qa/p\rfloor+r_a\), où \(qa\) est pair et \(p\) impair. Donc
\(\lfloor qa/p\rfloor\) et \(r_a\) ont la même parité, ce qui donne la formule.</p>
""") + preuve(
"5. La loi de réciprocité quadratique (Eisenstein)",
r"""<p>Pour \(p\neq q\) premiers impairs,
\(\legendre{p}{q}\legendre{q}{p}=(-1)^{\frac{p-1}{2}\cdot\frac{q-1}{2}}\).
De plus \(\legendre{2}{p}=1\) si et seulement si \(p\equiv\pm1\pmod8\).</p>""",
r"""Une somme de parties entières compte des points à coordonnées entières sous une droite. Les deux
symboles comptent les deux moitiés d'un même rectangle.""",
[r"Pour \(q\) impair, montrer que \(\sum_{a\in A}\lfloor qa/p\rfloor\) a la même parité que "
 r"\(\sum_{k=1}^{(p-1)/2}\lfloor qk/p\rfloor\) (remplacer \(a>p/2\) par \(p-a\)).",
 r"Interpréter cette dernière somme comme un nombre de points sous la droite \(y=\frac{q}{p}x\).",
 r"Faire de même en échangeant \(p\) et \(q\), puis compter tous les points du rectangle.",
 r"Pour \(\legendre{2}{p}\), appliquer directement la preuve 4 avec \(q=2\)."],
r"""
<p><strong>Se ramener à \(k\lt p/2\).</strong> Soit \(a\in A\) avec \(a>p/2\). Comme \(qa/p\) n'est pas
entier, \(\left\lfloor\frac{q(p-a)}{p}\right\rfloor=q-1-\left\lfloor\frac{qa}{p}\right\rfloor\). Or
\(q-1\) est pair : les deux parties entières ont la même parité. Quand \(a\) parcourt les pairs
supérieurs à \(p/2\), \(p-a\) parcourt les impairs inférieurs à \(p/2\). Avec les pairs inférieurs à
\(p/2\), on obtient tous les entiers de \(1\) à \(\frac{p-1}{2}\). Donc</p>
\[\legendre{q}{p}=(-1)^{S},\qquad S=\sum_{k=1}^{(p-1)/2}\left\lfloor\frac{qk}{p}\right\rfloor.\]
<p><strong>Compter des points.</strong> Considérons le rectangle des points entiers \((x,y)\) avec
\(1\le x\le\frac{p-1}{2}\) et \(1\le y\le\frac{q-1}{2}\). Aucun n'est sur la droite \(py=qx\), sinon
\(p\) diviserait \(x\). Pour \(x=k\) fixé, on a \(\frac{qk}{p}\lt\frac q2\), donc tous les entiers
\(y\) de \(1\) à \(\lfloor\frac{qk}{p}\rfloor\) sont dans le rectangle : \(S\) est le nombre de points
<em>sous</em> la droite.</p>
<p>En échangeant les rôles, \(\legendre{p}{q}=(-1)^{T}\), où \(T\) est le nombre de points
<em>au-dessus</em>. Tous les points étant d'un côté ou de l'autre,
\(S+T=\frac{p-1}{2}\cdot\frac{q-1}{2}\). D'où</p>
\[\legendre{q}{p}\legendre{p}{q}=(-1)^{S+T}=(-1)^{\frac{p-1}{2}\cdot\frac{q-1}{2}}.\]
<p><strong>Le cas de 2.</strong> Dans la preuve 4 avec \(q=2\), \(\lfloor 2a/p\rfloor\) vaut 1 si
\(a>p/2\), et 0 sinon. L'exposant est donc le nombre \(\nu\) de pairs \(a=2k\) avec \(a>p/2\), soit
\(\frac p4\lt k\le\frac{p-1}{2}\) : \(\nu=\frac{p-1}{2}-\lfloor\frac p4\rfloor\).</p>
<div class="table-wrap"><table><thead><tr><th>\(p\)</th><th>\(8m+1\)</th><th>\(8m+3\)</th>
<th>\(8m+5\)</th><th>\(8m+7\)</th></tr></thead><tbody>
<tr><td>\(\nu\)</td><td>\(2m\)</td><td>\(2m+1\)</td><td>\(2m+1\)</td><td>\(2m+2\)</td></tr>
<tr><td>\(\legendre{2}{p}\)</td><td>\(1\)</td><td>\(-1\)</td><td>\(-1\)</td><td>\(1\)</td></tr>
</tbody></table></div>
<p><strong>Pourquoi Jacobi suit les mêmes règles.</strong> Pour \(m,n\) impairs,
\((m-1)(n-1)\) est multiple de 4, donc \(\frac{mn-1}{2}\) et \(\frac{m-1}{2}+\frac{n-1}{2}\) ont la même
parité. De même \((m^2-1)(n^2-1)\) est multiple de 64, donc \(\frac{m^2n^2-1}{8}\) et
\(\frac{m^2-1}{8}+\frac{n^2-1}{8}\) ont la même parité. Les exposants s'ajoutent donc quand les symboles
se multiplient : en décomposant \(m\) et \(n\) en facteurs premiers, les formules démontrées pour les
premiers s'étendent aux entiers impairs positifs. (Si \(\pgcd(m,n)>1\), les deux symboles sont nuls.)</p>
""") + preuve(
"6. Extraire des racines modulo pq, c'est factoriser",
r"""<p>Soit \(n=pq\) avec \(p,q\) premiers impairs distincts. Un algorithme qui calcule une racine carrée
de tout carré modulo \(n\) permet de factoriser \(n\).</p>""",
r"""Un carré a quatre racines modulo \(n\). L'algorithme ne sait pas de laquelle on est parti : une fois
sur deux, il en rend une « autre », et la différence contient un facteur de \(n\).""",
[r"Décrire les quatre racines de \(x^2\) avec le théorème chinois.",
 r"Que vaut \(\pgcd(z-x,n)\) si \(z\equiv x\pmod p\) et \(z\equiv-x\pmod q\) ?",
 r"Expliquer pourquoi la probabilité de succès est \(\frac12\) à chaque essai."],
r"""
<p>On tire \(x\) au hasard, premier avec \(n\), et on donne \(a=x^2\bmod n\) à l'algorithme.</p>
<p><strong>Quatre racines.</strong> \(z^2\equiv x^2\pmod n\) équivaut à \(z\equiv\pm x\pmod p\) et
\(z\equiv\pm x\pmod q\). Par le théorème chinois, ces quatre choix de signes donnent quatre racines
distinctes : \(\pm x\) et \(\pm y\), où \(y\equiv x\pmod p\) et \(y\equiv-x\pmod q\).</p>
<p><strong>Le facteur.</strong> Si l'algorithme rend \(z=y\), alors \(p\mid z-x\). De plus
\(z-x\equiv-2x\pmod q\) n'est pas nul, car \(q\) est impair et ne divise pas \(x\). Donc
\(\pgcd(z-x,n)=p\). Si \(z=-y\), on trouve \(q\) de la même façon.</p>
<p><strong>La probabilité.</strong> L'algorithme ne voit que \(a\). Or les quatre racines avaient la même
chance d'être le \(x\) tiré : une fois sur deux, \(z\neq\pm x\). Après \(k\) essais indépendants, la
probabilité d'échec est \(2^{-k}\).</p>
""") + prof(r"""
<p>C'est l'argument de sécurité du chiffrement de <strong>Rabin</strong> : retrouver le message à partir
du chiffré \(x^2\bmod n\) est aussi difficile que factoriser. Pour RSA, on sait seulement que la
factorisation suffit à le casser ; la réciproque reste une question ouverte.</p>
""", "Dans le master")

_DEPART = r"""
def legendre(a, p):
    '''Symbole de Legendre (a/p), p premier impair : renvoie -1, 0 ou 1.
    Utilise le critère d'Euler et pow(a, e, p).'''
    pass


def jacobi(a, n):
    '''Symbole de Jacobi (a/n), n impair > 0, SANS factoriser n.
    Lève ValueError si n est pair ou négatif.'''
    # Tant que a n'est pas nul :
    #   1. sortir les facteurs 2 de a      (signe selon n mod 8)
    #   2. échanger a et n                 (signe si a et n valent 3 mod 4)
    #   3. réduire a modulo n
    # À la fin, si n != 1, le pgcd n'était pas 1 : le symbole est 0.
    pass


def paires(p):
    '''Nombre de x dans {1, ..., p-2} tels que x et x+1 soient des carrés modulo p.'''
    pass
"""

_TESTS = [
    {"appel": "legendre(14, 101)", "attendu": "1", "verif": "r == 1"},
    {"appel": "legendre(2, 13)", "attendu": "-1 (et non 12)", "verif": "r == -1"},
    {"appel": "legendre(26, 13)", "attendu": "0, car 13 divise 26", "verif": "r == 0"},
    {"appel": "jacobi(30, 53)", "attendu": "-1", "verif": "r == -1"},
    {"appel": "jacobi(1001, 9907)", "attendu": "-1", "verif": "r == -1"},
    {"appel": "jacobi(2, 15)", "attendu": "1, alors que 2 n'est pas un carré modulo 15", "verif": "r == 1"},
    {"appel": "jacobi(21, 35)", "attendu": "0, car pgcd(21, 35) = 7", "verif": "r == 0"},
    {"appel": "jacobi(-1, 7)", "attendu": "-1 (argument négatif)", "verif": "r == -1"},
    {"appel": "jacobi(3**200, 10**60 + 7)", "attendu": "1 : un carré, sur de très grands entiers", "verif": "r == 1"},
    {"appel": "jacobi(3, 10)", "attendu": "une erreur ValueError : n est pair", "leve": "ValueError"},
    {"appel": "paires(7)", "attendu": "1", "verif": "r == 1"},
    {"appel": "paires(101)", "attendu": "24, comme la formule", "verif": "r == 24"},
]

_IMPLEMENTER = r"""
<p class="lead">Trois fonctions : la première traduit Euler, la deuxième la réciprocité, la troisième
met à l'épreuve la formule que tu viens de démontrer.</p>
""" + atelier("arith-residus", r"""
<ul>
<li><code>legendre(a, p)</code> : une seule exponentiation. Attention, Python renvoie \(p-1\), pas \(-1\).</li>
<li><code>jacobi(a, n)</code> : renverser, réduire, recommencer, en suivant le signe.</li>
<li><code>paires(p)</code> : compte directement, sans utiliser la formule.</li>
</ul>
""", _DEPART, _TESTS,
    code_fichier("niveau1/arith_residus.py", "Corrigé : Legendre, Jacobi et paires de carrés")) + r"""

<h3>Factoriser avec une racine carrée</h3>
<p>Voici la preuve 6 en action. On triche pour fabriquer la racine \(y\) : on utilise \(p\) et \(q\). Dans
la vraie attaque, c'est l'algorithme d'extraction de racines qui la fournirait.</p>
""" + code_fichier("niveau1/racines_factorisation.py", "Une racine de trop, et n est factorisé") + sage_atelier(r"""
<p>Compare tes résultats à ceux de SageMath, puis change les nombres.</p>
""", r"""
print(legendre_symbol(14, 101), jacobi_symbol(1001, 9907))
print(Mod(14, 101).is_square(), Mod(14, 101).sqrt())
print(quadratic_residues(13))        # 0 est inclus
""")

_EXERCER = r"""
<p class="lead">Six exercices, du calcul au cryptosystème. Les exercices 3 à 5 reprennent des questions
classiques d'un TD de réciprocité quadratique.</p>
""" + exercice(1, "Application", r"""
<p>Calculer \(\legendre{30}{53}\) de deux façons : par le critère d'Euler, puis par la réciprocité.</p>
""", r"""<p>Pour Euler, calcule d'abord \(30^2\bmod53\) : une bonne surprise t'attend.</p>""", r"""
<p><u>Par Euler.</u> L'exposant est \(26\). \(30^2=900=16\times53+52\equiv-1\pmod{53}\), donc
\(30^{26}=(30^2)^{13}\equiv(-1)^{13}=-1\).</p>
<p><u>Par réciprocité.</u> \(30=2\times3\times5\).</p>
<p>\(53\equiv5\pmod8\), donc \(\legendre{2}{53}=-1\).</p>
<p>\(53\equiv1\pmod4\), donc \(\legendre{3}{53}=\legendre{53}{3}=\legendre{2}{3}=-1\).</p>
<p>De même \(\legendre{5}{53}=\legendre{53}{5}=\legendre{3}{5}=-1\), car les carrés modulo 5 sont 1 et 4.</p>
<p>Produit : \((-1)^3=\underline{-1}\). ✓</p>
""") + exercice(2, "Application", r"""
<p>Soit \(p\equiv3\pmod4\) un premier et \(a\) un carré non nul modulo \(p\).</p>
<ol><li>Montrer que \(x=a^{(p+1)/4}\bmod p\) est une racine carrée de \(a\).</li>
<li>Résoudre \(x^2\equiv13\pmod{23}\).</li>
<li>Que donne la formule si \(a\) n'est pas un carré ? Tester avec \(a=5\), \(p=23\).</li></ol>
""", r"""<p>Calcule \(x^2\) et fais apparaître \(a^{(p-1)/2}\).</p>""", r"""
<p><u>1.</u> \(\frac{p+1}{4}\) est entier car \(p\equiv3\pmod4\). On a
\(x^2=a^{(p+1)/2}=a^{(p-1)/2}\,a\equiv1\times a=a\) par Euler.</p>
<p><u>2.</u> \(\legendre{13}{23}=\legendre{23}{13}=\legendre{10}{13}=1\) (10 est dans la liste des carrés
modulo 13) : il y a des solutions. \(x=13^{6}\bmod23\) : \(13^2=169\equiv8\), \(13^4\equiv64\equiv18\),
\(13^6\equiv18\times8=144\equiv6\). Vérification : \(6^2=36\equiv13\). ✓ Donc
<u>\(x\equiv\pm6\pmod{23}\)</u>.</p>
<p><u>3.</u> Si \(a\) n'est pas un carré, \(a^{(p-1)/2}=-1\) et \(x^2=-a\). Ici \(5^6\equiv8\) et
\(8^2=64\equiv18=-5\) : la formule donne une racine de \(-a\). Il faut donc toujours vérifier.</p>
""", r"""<p>Voilà pourquoi beaucoup de courbes elliptiques, dont P-256, utilisent un premier
\(p\equiv3\pmod4\) : retrouver \(y\) à partir de \(x\) coûte une seule exponentiation.</p>""") + exercice(
3, "Raisonnement", r"""
<p>Déterminer tous les premiers \(p>5\) pour lesquels l'équation a une solution :</p>
<ol><li>\(x^2\equiv5\pmod p\) ;</li><li>\(x^2\equiv3\pmod p\).</li></ol>
""", r"""<p>Renverse le symbole. Pour 3, le signe dépend de \(p\) modulo 4 et le symbole de \(p\)
modulo 3 : raisonne modulo 12.</p>""", r"""
<p><u>1.</u> \(5\equiv1\pmod4\), donc \(\legendre{5}{p}=\legendre{p}{5}\), qui vaut 1 si et seulement si
<u>\(p\equiv\pm1\pmod5\)</u>.</p>
<p><u>2.</u> \(\legendre{3}{p}=(-1)^{(p-1)/2}\legendre{p}{3}\). Un premier \(p>5\) vaut 1, 5, 7 ou 11
modulo 12.</p>
<div class="table-wrap"><table><thead><tr><th>\(p\bmod12\)</th><th>1</th><th>5</th><th>7</th><th>11</th></tr></thead>
<tbody><tr><td>\((-1)^{(p-1)/2}\)</td><td>1</td><td>1</td><td>−1</td><td>−1</td></tr>
<tr><td>\(\legendre{p}{3}\)</td><td>1</td><td>−1</td><td>1</td><td>−1</td></tr>
<tr><td>\(\legendre{3}{p}\)</td><td>1</td><td>−1</td><td>−1</td><td>1</td></tr></tbody></table></div>
<p>Donc 3 est un carré si et seulement si <u>\(p\equiv\pm1\pmod{12}\)</u>.</p>
""", r"""<p>Pour 15 ou 6, on multiplie les symboles des facteurs, puis on regroupe les cas modulo le
bon entier.</p>""") + exercice(4, "Raisonnement", r"""
<p>Soit \(p\) premier impair et \(a\) non divisible par \(p\).</p>
<ol><li>Combien y a-t-il de couples \((x,y)\in\Fp^2\) tels que \(x^2-y^2=a\) ?</li>
<li>En comptant ces couples d'une autre façon, montrer que
\(\displaystyle\sum_{y=0}^{p-1}\legendre{y^2+a}{p}=-1\).</li>
<li>Que vaut cette somme si \(p\mid a\) ?</li></ol>
""", r"""<p>(1) Factorise et pose \(u=x-y\), \(v=x+y\). (2) À \(y\) fixé, combien de \(x\) vérifient
\(x^2=y^2+a\) ?</p>""", r"""
<p><u>1.</u> Posons \(u=x-y\), \(v=x+y\). Comme 2 est inversible modulo \(p\), \((x,y)\mapsto(u,v)\) est
une bijection. L'équation devient \(uv=a\neq0\) : on choisit \(u\neq0\), puis \(v=a u^{-1}\). Il y a
<u>\(p-1\) couples</u>.</p>
<p><u>2.</u> À \(y\) fixé, le nombre de \(x\) est \(1+\legendre{y^2+a}{p}\). En sommant sur \(y\) :</p>
\[p-1=\sum_{y=0}^{p-1}\left(1+\legendre{y^2+a}{p}\right)=p+\sum_{y=0}^{p-1}\legendre{y^2+a}{p}.\]
<p>D'où la somme vaut <u>\(-1\)</u>.</p>
<p><u>3.</u> La somme devient \(\sum_{y}\legendre{y^2}{p}\) : le terme \(y=0\) vaut 0 et les autres valent
1. Total : <u>\(p-1\)</u>.</p>
""", r"""<p>Compter le même ensemble de deux façons donne une identité gratuite. C'est exactement
ainsi qu'on compte les points d'une courbe \(y^2=f(x)\) : \(p+\sum_x\legendre{f(x)}{p}\) points
affines.</p>""") + exercice(5, "Raisonnement", r"""
<p>Soit \(p>3\) premier. Montrer que \(-3\) est un carré modulo \(p\) si et seulement si
\(p\equiv1\pmod3\) :</p>
<ol><li>avec un élément \(x\neq1\) tel que \(x^3=1\) ;</li><li>avec la réciprocité.</li></ol>
""", r"""<p>Si \(x^3=1\) et \(x\neq1\), alors \(x^2+x+1=0\). Calcule \((2x+1)^2\). Pour trouver un tel
\(x\) quand \(3\mid p-1\), regarde les puissances \(y^{(p-1)/3}\).</p>""", r"""
<p><u>1. Si \(p\equiv1\pmod3\).</u> Le polynôme \(X^{(p-1)/3}-1\) a au plus \(\frac{p-1}{3}\) racines. Il
existe donc \(y\neq0\) avec \(x=y^{(p-1)/3}\neq1\), et \(x^3=y^{p-1}=1\). De
\((x-1)(x^2+x+1)=0\) on tire \(x^2+x+1=0\). Alors
\((2x+1)^2=4(x^2+x+1)-3=-3\) : \(-3\) est un carré.</p>
<p><u>Réciproquement</u>, si \(s^2=-3\), posons \(x=\frac{s-1}{2}\). Alors \(2x+1=s\), donc
\(4(x^2+x+1)=s^2+3=0\), puis \(x^3=1\). Si \(x=1\), on aurait \(3=0\), exclu car \(p>3\). Supposons
\(p\equiv2\pmod3\) : \(p-1=3k+1\), donc \(1=x^{p-1}=(x^3)^kx=x\), contradiction. Comme \(p\neq3\), il reste
\(p\equiv1\pmod3\).</p>
<p><u>2.</u> \(\legendre{-3}{p}=\legendre{-1}{p}\legendre{3}{p}
=(-1)^{\frac{p-1}{2}}(-1)^{\frac{p-1}{2}}\legendre{p}{3}=\legendre{p}{3}\), qui vaut 1 si et seulement si
\(p\equiv1\pmod3\).</p>
""") + exercice(6, "Problème — vers le master", r"""
<p><strong>Chiffrement de Goldwasser-Micali.</strong> Bob choisit \(p=7\), \(q=11\), publie \(n=77\) et
\(y=6\), et garde \(p,q\) secrets. Pour chiffrer un bit \(b\), Alice tire \(r\) premier avec \(n\) et
envoie \(c=y^b r^2\bmod n\).</p>
<ol>
<li>Vérifier que 6 n'est un carré ni modulo 7, ni modulo 11. Que vaut \(\legendre{6}{77}\) ?</li>
<li>Alice chiffre \(b=1\) avec \(r=2\), puis \(b=0\) avec \(r=3\). Calculer les deux chiffrés.</li>
<li>Comment Bob déchiffre-t-il ? Le faire sur les deux chiffrés.</li>
<li>Pourquoi un espion qui calcule \(\legendre{c}{77}\) n'apprend-il rien ?</li>
<li>Pourquoi faut-il un nouveau \(r\) à chaque bit ?</li>
<li>Montrer que le produit de deux chiffrés est un chiffré de \(b\oplus b'\).</li>
</ol>
""", r"""<p>Pour (3), regarde le symbole de \(c\) modulo 7 seulement. Pour (6), distingue le cas
\(b=b'=1\) : que devient \(y^2\) ?</p>""", r"""
<p><u>1.</u> Les carrés modulo 7 sont \(1,2,4\) ; modulo 11, \(1,3,4,5,9\). Le nombre 6 n'y est pas. Donc
\(\legendre{6}{77}=(-1)(-1)=1\).</p>
<p><u>2.</u> \(b=1\) : \(c=6\times4=\underline{24}\). \(b=0\) : \(c'=\underline{9}\).</p>
<p><u>3.</u> \(\legendre{c}{7}=\legendre{y}{7}^b\legendre{r}{7}^2=(-1)^b\). Bob calcule donc
\(\legendre{c}{7}\) : \(1\) donne \(b=0\), \(-1\) donne \(b=1\). \(24\equiv3\) n'est pas un carré modulo 7 :
\(b=1\). \(9\equiv2\) en est un : \(b=0\). ✓</p>
<p><u>4.</u> \(\legendre{c}{77}=\legendre{y}{77}^b\legendre{r}{77}^2=1\) dans tous les cas. Distinguer les
vrais carrés des faux sans \(p\) ni \(q\) est l'hypothèse de sécurité du schéma.</p>
<p><u>5.</u> Sans \(r\) aléatoire, il n'y aurait que deux chiffrés possibles, et l'espion les
reconnaîtrait. Si le même \(r\) sert deux fois, deux chiffrés égaux révèlent deux bits égaux.</p>
<p><u>6.</u> \(cc'=y^{b+b'}(rr')^2\). Si \(b+b'\le1\), c'est un chiffré de \(b+b'=b\oplus b'\). Si
\(b=b'=1\), \(y^2(rr')^2=(yrr')^2\) est un chiffré de \(0=1\oplus1\). Ici
\(24\times9=216\equiv62\pmod{77}\), et \(62\equiv6\) n'est pas un carré modulo 7 : on déchiffre
\(1=1\oplus0\). ✓</p>
""", r"""<p>Avec \(n=77\), tout le monde sait factoriser : l'exemple sert à calculer, pas à protéger.
La question 6 dit que ce chiffrement est <em>homomorphe</em> pour le XOR.</p>""")

_SORTIE = qcm("sortie", [
    (r"\(\legendre{a}{n}=1\) avec \(n\) composé impair. Que peut-on conclure ?",
     [r"\(a\) est un carré modulo \(n\)", r"\(a\) n'est pas un carré modulo \(n\)",
      r"On ne peut pas conclure", r"\(n\) est premier"], 2,
     r"Exemple : \(\legendre{2}{15}=1\), mais 2 n'est pas un carré modulo 15. Seul \(-1\) permet de conclure."),
    (r"Que vaut \(\legendre{7}{11}\) ?",
     [r"\(\legendre{11}{7}\)", r"\(-\legendre{11}{7}\)", r"\(0\)", r"\(\legendre{7}{4}\)"], 1,
     r"7 et 11 valent tous deux 3 modulo 4 : on renverse en changeant le signe."),
    (r"Pour quels premiers impairs \(p\) l'entier \(-1\) est-il un carré modulo \(p\) ?",
     [r"\(p\equiv1\pmod4\)", r"\(p\equiv3\pmod4\)", r"\(p\equiv\pm1\pmod8\)", "Tous"], 0,
     r"\(\legendre{-1}{p}=(-1)^{(p-1)/2}\), qui vaut 1 exactement quand \(\frac{p-1}{2}\) est pair."),
    (r"Combien l'équation \(x^2\equiv a\pmod p\) a-t-elle de solutions ?",
     [r"\(2\legendre{a}{p}\)", r"\(1+\legendre{a}{p}\)", r"\(\frac12\left(1+\legendre{a}{p}\right)\)",
      r"Toujours 2"], 1,
     r"2 pour un carré non nul, 1 pour \(a\equiv0\), 0 sinon : c'est \(1+\legendre{a}{p}\)."),
    (r"Dans la preuve d'Eisenstein, que comptent les deux sommes de parties entières ?",
     [r"Les carrés modulo \(p\) et modulo \(q\)", r"Les points entiers de part et d'autre d'une droite",
      r"Les diviseurs de \(pq\)", r"Les racines d'un polynôme"], 1,
     r"Ensemble, elles comptent tous les points d'un rectangle de \(\frac{p-1}{2}\cdot\frac{q-1}{2}\) points."),
])

_RETENIR = a_retenir([
    r"Euler : \(\legendre{a}{p}\equiv a^{(p-1)/2}\pmod p\), donc le symbole est multiplicatif.",
    r"Réciprocité : on renverse, et on change le signe seulement si \(p\equiv q\equiv3\pmod4\).",
    r"\(\legendre{2}{p}=1\iff p\equiv\pm1\pmod8\) ; \(\legendre{-1}{p}=1\iff p\equiv1\pmod4\).",
    r"\(\sum_x\legendre{x}{p}=0\) et \(\sum_x\legendre{x(x+1)}{p}=-1\).",
    r"Existence : écrire l'indicatrice \(\frac12\left(1+\legendre{a}{p}\right)\), sommer, montrer que le total est non nul.",
    r"Jacobi se calcule sans factoriser ; s'il vaut 1, il ne prouve pas que \(a\) est un carré.",
    r"Racines carrées modulo \(pq\) et factorisation : deux problèmes de même difficulté.",
]) + r"""
<p class="dl">Pour aller plus loin : chapitre « Réciprocité quadratique » du cours de théorie des nombres
du M1 (UCAD, Pr Amadou Tall). La preuve 3 suit la méthode présentée en exposé par des étudiants du M1 MCS
(décembre 2026).</p>
"""

RESIDUS = noeud(_ENTREE, _COMPRENDRE, _DEMONTRER, _IMPLEMENTER, _EXERCER, _SORTIE, _RETENIR)
