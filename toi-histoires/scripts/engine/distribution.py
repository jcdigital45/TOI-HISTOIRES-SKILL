"""Familles de personnages prêtes. Un seul mot change toute la distribution :
  'blanc'    (par défaut) têtes blanches, style du format
  'africain' peaux brunes, pagne, boubou, coiffures afro
  'varie'    peaux et origines mélangées
D=distribution('blanc') -> dict(toi, maman, papa, ami, amie, prof, mamie, papi, voisin). Garde seulement ceux dont l'histoire a besoin."""
from .toon import Toon
def distribution(style='blanc',*noms):
    B=dict(
     toi=dict(size=.8),
     maman=dict(hair='chignon',hair_col='#7a3f1c',top='pull',top_col='#e0304a',trim='#ffffff',bottom='jean',bottom_col='#2f4a8a',lash=True),
     papa=dict(hair='court',hair_col='#4a2a18',top='chemise',top_col='#5b8def',bottom='costume',bottom_col='#4a4668',moustache='petite',wide=1.1),
     ami=dict(size=.86,hair='herisse',hair_col='#e0a030',top='maillot',top_col='#1f9d6b',trim='#ffffff',bottom='short',bottom_col='#ffffff',acc=('chaussettes',)),
     amie=dict(size=.86,hair='queue',hair_col='#c4562a',top='tshirt',top_col='#8a5cf0',bottom='jean',bottom_col='#2f4a8a',lash=True),
     prof=dict(hair='chauve',hair_col='#8d86a0',age='vieux',top='pull',top_col='#3f6fc4',trim='#ffffff',bottom='costume',bottom_col='#4a4668',moustache='grande',lunettes='#33304a'),
     mamie=dict(size=.95,hair='chignon',hair_col='#c9c4d6',age='vieux',top='robe',top_col='#7a9e6b',lunettes='#8a5a3c',lash=True),
     papi=dict(size=.97,hair='chauve',hair_col='#c9c4d6',age='vieux',top='pull',top_col='#a8643c',bottom='costume',bottom_col='#5a5068',lunettes='#33304a'),
     voisin=dict(hair='side',hair_col='#2a1a3e',top='veste',top_col='#c9553b',bottom='jean',bottom_col='#35506b',wide=1.12))
    if style=='africain':
        peau=dict(toi='brun',maman='brun',papa='ebene',ami='caramel',amie='ebene',prof='brun',mamie='brun',papi='ebene',voisin='caramel')
        for n,k in peau.items():B[n]['skin']=k
        B['toi'].update(hair='frise',hair_col='#241820',top_col='#ffb71f',trim='#ffffff',bottom_col='#2f4a8a')
        B['maman'].update(hair_col='#241820',top='pagne',top_col='#e2503c',trim='#ffcf3a',pattern='fleurs',pat_col='#ffe08a',chapeau='turban',chapeau_col='#1f8a7a',acc=('bracelets',))
        B['papa'].update(hair_col='#1d1512',top='boubou',top_col='#3f8fd6',trim='#ffe08a',bottom='pyjama',bottom_col='#2d5f9a')
        B['ami'].update(hair='fade',hair_col='#1d1512');B['amie'].update(hair='tresses',hair_col='#1d1512');B['voisin'].update(hair='court',hair_col='#1d1512',top='boubou',trim='#fff3cf',chapeau='calot',chapeau_col='#ffffff')
        B['mamie'].update(top='pagne',top_col='#6c5ce7',trim='#ffcf3a',pattern='pois',pat_col='#ffe08a',chapeau='turban',chapeau_col='#e2503c');B['papi'].update(top='boubou',top_col='#f3e3c0',bottom='pyjama',bottom_col='#e6d3aa')
    elif style=='varie':
        for n,k in dict(maman='clair',papa='brun',ami='caramel',amie='ebene',prof='clair',mamie='clair',papi='brun',voisin='miel').items():B[n]['skin']=k
        B['toi'].update(skin='miel');B['papa'].update(hair='fade',hair_col='#1d1512');B['ami'].update(hair='frise',hair_col='#241820');B['amie'].update(hair='afro',hair_col='#1d1512')
    elif style!='blanc':raise KeyError("style : 'blanc', 'africain' ou 'varie'")
    return {n:Toon(n,**B[n]) for n in(noms or B)}
