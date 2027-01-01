"""Familles de personnages prêtes, toujours habillées haut de gamme : tissus nets, boutons dorés, souliers vernis. Un seul mot change toute la distribution :
  'blanc'    (par défaut) têtes blanches, style du format
  'africain' peaux brunes, boubous et pagnes brodés d'or, coiffures afro
  'varie'    peaux et origines mélangées
D=distribution('blanc') -> dict(toi, maman, papa, ami, amie, prof, mamie, papi, voisin, garde, soeur, soeur_1826). Garde seulement ceux dont l'histoire a besoin."""
from .toon import Toon
OR='#dba832';NUIT='#17192a';VERNI='#1b1a24'
ROSE='#ff399a'

def petite_soeur(nom='soeur', *, style='blanc', jour=1, tenue=None, sac=None, sac_col=ROSE):
    """Deux âges d’un même personnage. Tenue et sac restent indépendants de la taille."""
    if jour not in (1, 1826):
        raise ValueError("jour doit valoir 1 ou 1826")
    if tenue is None:
        tenue = 'pyjama' if jour == 1 else 'ecole'
    if tenue not in ('pyjama', 'ecole'):
        raise ValueError("tenue doit valoir 'pyjama' ou 'ecole'")
    if sac is None:
        sac = tenue == 'ecole'
    peau = {'blanc': None, 'africain': 'brun', 'varie': 'miel'}[style]
    taille, tete = (.56, 1.15) if jour == 1 else (.73, 1.06)
    accessoires = ('sac',) if sac else ()
    if tenue == 'pyjama':
        vetements = dict(top='pyjama', top_col='#ff69ac', trim='#ffeff8',
                         bottom='pyjama', bottom_col='#ff69ac',
                         soulier='lapin', shoe='#fff7fc', shoe_col=ROSE)
    else:
        accessoires += ('chaussettes',)
        vetements = dict(top='blazer', top_col='#6932d8', revers='#955bff',
                         inner='#ffffff', cou='papillon', trim=ROSE,
                         bottom='jupe', bottom_col='#5921b9',
                         soulier='cuir', shoe='#302074', shoe_col='#8e44ec')
    return Toon(nom, size=taille, head=tete, skin=peau, hair='couettes',
                hair_col='#814020', attaches_col=ROSE, lash=True, acc=accessoires,
                sac_col=sac_col, **vetements)

def distribution(style='blanc',*noms):
    B=dict(
     toi=dict(size=.8,hair_col='#100b19',top='blazer',top_col='#ff8211',inner='#1c1b28',bottom='costume',bottom_col='#262a44',acc=('montre',)),
     maman=dict(hair='chignon',hair_col='#7a3f1c',top='robe',top_col='#c4203c',trim=OR,bottom='soiree',bottom_col='#c4203c',lash=True,soulier='talon',shoe=OR,acc=('perles','boucles')),
     papa=dict(hair='court',hair_col='#4a2a18',top='costume',top_col='#2a3f7a',trim=OR,bottom='costume',bottom_col='#2a3f7a',moustache='petite',wide=1.1,soulier='cuir',shoe=VERNI,acc=('montre',)),
     ami=dict(size=.86,hair='herisse',hair_col='#e0a030',top='blazer',top_col='#14805a',inner='#fbf7ee',bottom='costume',bottom_col='#efe6d2',acc=('collier',)),
     amie=dict(size=.86,hair='queue',hair_col='#c4562a',top='blazer',top_col='#fbf3e4',inner='#7a4bd8',revers='#7a4bd8',bottom='jupe',bottom_col='#7a4bd8',lash=True,soulier='cuir',shoe='#7a2f8a',acc=('boucles',)),
     prof=dict(hair='chauve',hair_col='#8d86a0',age='vieux',top='costume',top_col='#4a4f66',cou='papillon',trim='#8a1f38',bottom='costume',bottom_col='#4a4f66',moustache='grande',lunettes=OR,soulier='cuir',shoe='#5a2c18'),
     mamie=dict(size=.95,hair='chignon',hair_col='#c9c4d6',age='vieux',top='robe',top_col='#5b3aa0',trim=OR,bottom='soiree',bottom_col='#5b3aa0',lunettes=OR,lash=True,soulier='talon',shoe=OR,acc=('perles','boucles')),
     papi=dict(size=.97,hair='chauve',hair_col='#c9c4d6',age='vieux',top='blazer',top_col='#7a1f34',inner='#f7efe0',revers=NUIT,bottom='costume',bottom_col='#2b2d3e',lunettes='#33304a',soulier='cuir',shoe=VERNI),
     voisin=dict(hair='side',hair_col='#2a1a3e',top='costume',top_col='#f3ece0',inner=NUIT,revers='#d9cdb8',cou='ouvert',trim=OR,bottom='costume',bottom_col='#f3ece0',wide=1.12,soulier='cuir',shoe='#7a3a1c',acc=('collier','montre')))
    if style=='africain':
        peau=dict(toi='brun',maman='brun',papa='ebene',ami='caramel',amie='ebene',prof='brun',mamie='brun',papi='ebene',voisin='caramel')
        for n,k in peau.items():B[n]['skin']=k
        B['toi'].update(hair='frise',hair_col='#241820')
        B['maman'].update(hair_col='#241820',top='pagne',top_col='#b81f3a',trim=OR,bottom='jean',pattern='fleurs',pat_col='#ffd873',chapeau='turban',chapeau_col='#b81f3a',acc=('bracelets','collier','boucles'))
        B['papa'].update(hair_col='#1d1512',top='boubou',top_col='#2458b8',trim='#f0c14a',bottom='pyjama',bottom_col='#1c3f86',chapeau='calot',chapeau_col='#2458b8')
        B['ami'].update(hair='fade',hair_col='#1d1512');B['amie'].update(hair='tresses',hair_col='#1d1512');B['voisin'].update(hair='court',hair_col='#1d1512',top='boubou',top_col='#fbf6ea',trim=OR,bottom='pyjama',chapeau='calot',chapeau_col='#fbf6ea',acc=('montre',))
        B['mamie'].update(top='pagne',top_col='#5b3aa0',trim=OR,bottom='jean',pattern='pois',pat_col='#ffd873',chapeau='turban',chapeau_col='#5b3aa0',acc=('bracelets','perles','boucles'));B['papi'].update(top='boubou',top_col='#14704f',trim='#f0c14a',bottom='pyjama',bottom_col='#0f5a40',chapeau='calot',chapeau_col='#14704f')
    elif style=='varie':
        for n,k in dict(maman='clair',papa='brun',ami='caramel',amie='ebene',prof='clair',mamie='clair',papi='brun',voisin='miel').items():B[n]['skin']=k
        B['toi'].update(skin='miel');B['papa'].update(hair='fade',hair_col='#1d1512');B['ami'].update(hair='frise',hair_col='#241820');B['amie'].update(hair='afro',hair_col='#1d1512')
    elif style!='blanc':raise KeyError("style : 'blanc', 'africain' ou 'varie'")
    B['garde']=dict(size=1.16, head=.94, wide=1.32, hair='court', hair_col='#100e1a',
                     skin={'blanc':None, 'africain':'ebene', 'varie':'brun'}[style],
                     top='costume', top_col='#101322', revers='#292941',
                     inner='#ffffff', cou='cravate', trim='#ed1235',
                     bottom='costume', bottom_col='#101322', soulier='cuir',
                     shoe='#10101a', lunettes='#080816', solaires=True, brow=1.3)
    jours = {'soeur': 1, 'soeur_1826': 1826}
    return {n: petite_soeur(n, style=style, jour=jours[n]) if n in jours else Toon(n, **B[n])
            for n in (noms or (*B, *jours))}
