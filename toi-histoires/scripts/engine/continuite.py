"""Contrôles d'écriture et de montage sans calculer une seule image."""
from dataclasses import dataclass, field
import json
from math import isfinite
from pathlib import Path
from statistics import median


@dataclass
class Bilan:
    erreurs: list = field(default_factory=list)
    avis: list = field(default_factory=list)
    infos: list = field(default_factory=list)

    def afficher(self):
        for groupe, prefixe in [(self.infos,'  '),(self.avis,'À revoir — '),(self.erreurs,'Erreur — ')]:
            for item in groupe:
                print(prefixe + item)
        print(f'{len(self.erreurs)} erreur(s), {len(self.avis)} point(s) à relire.')
        return int(bool(self.erreurs))


def texte(v):
    return isinstance(v, str) and bool(v.strip())


def seconde(v):
    return type(v) in (int,float) and isfinite(v) and v >= 0


def verifier_arc(data):
    b = Bilan()
    if not isinstance(data,dict):
        b.erreurs.append('Le scénario doit être un objet JSON.')
        return b
    duree, roles, scenes = (data.get(k) for k in ('duree','roles','sequences'))
    if not seconde(duree) or not duree:
        b.erreurs.append('Durée totale attendue en secondes positives.')
    if not isinstance(roles,dict) or 'toi' not in roles:
        b.erreurs.append('Renseigner les rôles, dont toi.')
        roles = {}
    for nom,fiche in roles.items():
        for k in ('desir','geste','erreur','voix'):
            if not isinstance(fiche,dict) or not texte(fiche.get(k)):
                b.erreurs.append(f'{nom} — renseigner {k}.')
    if not isinstance(scenes,list) or not scenes:
        b.erreurs.append('Ajouter des séquences dans sequences.')
        return b
    jalons = ['accroche','victoire','prix','choix','fin']
    etapes, decisions, graines, rappels = [], set(), {}, set()
    t = 0
    for i, scene in enumerate(scenes,1):
        if not isinstance(scene,dict):
            b.erreurs.append(f'Séquence {i} illisible.')
            continue
        fin, fonction, qui = (scene.get(k) for k in ('fin','etape','qui'))
        for k in ('question','decision','preuve'):
            if not texte(scene.get(k)):
                b.erreurs.append(f'Séquence {i} — renseigner {k}.')
        if not texte(qui) or qui not in roles:
            b.erreurs.append(f'Séquence {i} — rôle inconnu {qui!r}.')
        else:
            decisions.add(qui)
        if fonction != 'scene':
            etapes.append(fonction)
        if fonction == 'choix' and not texte(scene.get('cout')):
            b.erreurs.append(f'Séquence {i} — préciser le coût du choix dans cout.')
        for cle in ('reprend','plante'):
            items = scene.get(cle,[])
            if not isinstance(items,list) or not all(texte(x) for x in items):
                b.erreurs.append(f'Séquence {i} — liste de noms attendue pour {cle}.')
                continue
            for x in items:
                if cle == 'plante':
                    if x in graines:
                        b.erreurs.append(f'Séquence {i} — {x} déjà préparé. Utiliser reprend.')
                    graines[x] = i
                elif x not in graines:
                    b.erreurs.append(f'Séquence {i} — {x} revient sans préparation.')
                else:
                    rappels.add(x)
        if not seconde(fin) or fin <= t:
            b.erreurs.append(f'Séquence {i} — fin non croissante ou invalide.')
            continue
        b.infos.append(f"{t:g}–{fin:g} s   {qui}   {scene.get('question','')}")
        if fin - t > 210:
            b.avis.append(f'Séquence {i} — repérer une décision intermédiaire sur {fin-t:g} s.')
        t = fin
    if etapes != jalons or not all(isinstance(s,dict) and s.get('etape')==e for s,e in
                                    ((scenes[0],'accroche'),(scenes[-1],'fin'))):
        b.erreurs.append('Commencer par accroche, puis victoire, prix, choix et finir par fin. Intercaler scene au besoin.')
    if t != duree:
        b.erreurs.append(f'La dernière fin ({t:g} s) diffère de la durée annoncée ({duree} s).')
    for nom in sorted(roles.keys()-decisions):
        b.avis.append(f'{nom} ne prend aucune décision autonome.')
    for x in sorted(graines.keys()-rappels):
        b.erreurs.append(f'Le détail {x} de la séquence {graines[x]} reste sans retour.')
    if not rappels:
        b.avis.append('Chercher un geste ou un objet à reprendre dans la dernière scène.')
    b.infos.append(f'{len(scenes)} séquences, {len(rappels)} détails repris. Vérifier le sens à la lecture.')
    return b


def arc(fichier):
    try:
        data = json.loads(Path(fichier).read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        print('Scénario illisible —',exc)
        return 1
    return verifier_arc(data).afficher()


# Les attributs temporaires du dessin (position écran, cache...) sont exclus.
IDENTITE = ('size','head','wide','hair','hair_col','top','top_col','trim','inner',
            'bottom','bottom_col','shoe','shoe_col','soulier','cou','revers','pattern',
            'pat_col','lash','brow','moustache','moustache_col','barbe','lunettes',
            'chapeau','chapeau_col','acc','skin','age','badge','sac_col','attaches_col',
            'solaires','espece','collier','ventre','col','noeud')


def verifier_parties(parties):
    b = Bilan()
    memoire, precedent, total = {}, None, 0
    parties = list(parties)
    if not parties:
        b.erreurs.append('Indiquer au moins une partie.')
    for i,(dossier,m) in enumerate(parties,1):
        label = f'{i} · {Path(dossier).name}'
        def erreur(msg):
            b.erreurs.append(label+' — '+msg)
        def avis(msg):
            b.avis.append(label+' — '+msg)
        film = m.Histoire
        t, durees, plans = 0, [], set()
        tenues = getattr(m,'TENUES',{})
        if not isinstance(tenues,dict):
            erreur('TENUES attend un dictionnaire.')
            tenues = {}
        for nom,fin in film.cuts:
            if not seconde(fin) or fin<=t:
                erreur(f'Fin invalide ou non croissante pour {nom}.')
                continue
            if not callable(getattr(film,nom,None)):
                erreur(f'Plan {nom} absent.')
            if fin-t>3.5 and not texte(tenues.get(nom)):
                avis(f'{nom} dure {fin-t:.2f} s. Vérifier le jeu ou noter son intention dans TENUES.')
            if fin-t<1/30:
                avis(f'{nom} dure moins d’une image.')
            durees.append(fin-t)
            plans.add(nom)
            t=fin
        if not durees:
            erreur('Aucun plan utilisable.')
            continue
        for nom in tenues.keys()-plans:
            avis(f'Tenue sans plan correspondant ({nom}).')
        fin=getattr(film,'END',0) or t
        if not seconde(fin):
            erreur('END invalide.')
            fin=t
        if fin < t-1/60:
            erreur('END coupe le dernier plan.')
        if fin > t+1/60 and i<len(parties):
            erreur('END ajoute du noir à la jonction.')
        total+=fin
        lignes={}
        for code, phrase,*opts in m.LINES:
            if code in lignes:
                erreur(f'Réplique dupliquée ({code}).')
            lignes[code]=phrase
            if not texte(phrase):
                erreur(f'Réplique vide ({code}).')
        fichier=Path(dossier)/'voix.json'
        if fichier.is_file():
            try:
                voix=json.loads(fichier.read_text(encoding='utf-8'))
                plages=voix['lines']
                if set(lignes)!=set(plages):
                    erreur('Les répliques et voix.json divergent. Relancer voix.')
                for code,(a,z) in plages.items():
                    if not seconde(a) or not seconde(z) or z<a:
                        erreur(f'Plage vocale invalide ({code}).')
                    elif z>fin+1/60:
                        erreur(f'Réplique {code} coupée de {z-fin:.2f} s à la fin du film.')
                # Champs facultatifs. Une phrase peut franchir une coupe ordinaire.
                for code,_txt,*opts in m.LINES:
                    if not opts or 'plan' not in opts[0] or code not in plages:
                        continue
                    nom=opts[0]['plan']
                    arret=dict(film.cuts).get(nom)
                    if arret is None:
                        erreur(f'Plan de fin inconnu pour la réplique {code}.')
                    elif plages[code][1] > arret + 1/60:
                        avis(f'La réplique {code} dépasse le plan {nom}. Vérifier le raccord sonore.')
                if 'words' in voix:
                    from .voice import words
                    mots=[(c,mot) for c,mot,*_ in voix['words'] if c is not None]
                    attendus=[(c,w) for c,phrase in lignes.items() for w in words(phrase)]
                    if mots!=attendus:
                        erreur('Le texte a changé depuis le calage. Relancer voix.')
            except (KeyError,TypeError,ValueError,AttributeError,OSError) as exc:
                erreur(f'voix.json illisible ({exc}).')
        elif lignes:
            avis('Voix non calée. Contrôler les temps après la commande voix.')
        debut=getattr(m,'RACCORD_DEBUT',None)
        if i>1:
            if precedent is None or debut is None:
                avis('Raccord incomplet. Relire les mains, les accessoires et les regards.')
            elif precedent!=debut:
                erreur('RACCORD_DEBUT diffère du RACCORD_FIN précédent.')
        precedent=getattr(m,'RACCORD_FIN',None)
        for nom,personne in film().T.items():
            fiche={k:repr(getattr(personne,k,None)) for k in IDENTITE}
            if nom in memoire:
                diff=[k for k in fiche if memoire[nom][k]!=fiche[k]]
                if diff:
                    erreur(f"{nom} change ({', '.join(diff)}). Corriger ou nommer la variante.")
            memoire[nom]=fiche
        b.infos.append(f'{label}   {fin:g} s, {len(durees)} plans, médiane {median(durees):.2f} s, {len(lignes)} répliques.')
    b.infos.append(f'Durée cumulée {total:g} s.')
    return b
