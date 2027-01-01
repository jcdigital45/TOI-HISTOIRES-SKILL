"""Parcourir toutes les poses de Pas touche ! sans dessiner le moindre plan."""
from pathlib import Path
import runpy
import sys
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
from engine.render import cam, project
from engine.moves import ancre
from engine.studio import FPS


class Scene(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = runpy.run_path(str(ROOT/'exemples'/'pas-touche'/'film.py'))
        cls.film = cls.module['Histoire']()
        cls.film.scene = lambda lieu, vue, lumiere, acteurs, **kw: (vue, acteurs)

    def test_parcours(self):
        film = self.film
        self.assertEqual(film.cuts[-1][1], film.END)
        self.assertTrue(all(b>a for _,a,b in film.shots))
        for i in range(round(FPS*film.END)):
            vue, acteurs = film.frame(i,1920,1080)
            matrice = cam(*vue[:3],1920,1080)
            for nom,q,f,pos,cap in acteurs:
                j = film.T[nom].bones(q,pos,cap)
                self.assertTrue(np.isfinite([*j['aL'],*j['aR'],*j['lL'],*j['lR'],j['head']]).all())
                x,y,z = project(matrice,j['head'])
                self.assertGreater(z,0.)
                r = j['kh']*matrice['F']/z
                if not 1.9 <= film.now < 3.85:  # insert des deux mains
                    self.assertGreater(min(x,1920-x,y,1080-y),r*.95,(nom,i))
                self.assertTrue(np.isfinite(f['look'] if 'look' in f else (0,0)).all())

    def test_tempo_et_distribution(self):
        f = self.film
        for t,n in ((9.,0),(self.module['COUPS'][0],1),(self.module['COUPS'][1],6)):
            _,acteurs = f.frame(round(t*FPS),1920,1080)
            gardes = [q for nom,q,*_ in acteurs if nom=='garde']
            self.assertEqual(len(gardes),6)
            self.assertEqual(sum(q['hR']['hand']=='rest' for q in gardes),n)
        self.assertEqual({o['qui'] for _,_,o in self.module['LINES']},{'soeur','narrateur','toi'})

    def test_passage_du_cookie(self):
        f = self.film
        for i in range(100,111):
            u = i/FPS
            duo = f.duo(u)
            objet = self.module['COOKIE']
            porteur = [n for n,q,*_ in duo if any(q[h].get('over') is objet for h in ('hL','hR'))]
            self.assertEqual(porteur,['toi' if u<self.module['PRISE'] else 'soeur'])
            if 3.4<=u<=3.65:
                xyz = [ancre(f.T[n],q,p,cap,main) for (n,q,_,p,cap),main in zip(duo,'LR')]
                # Les poignets se partagent les deux bords. L'ancre centrale reste fixe.
                main=duo[0][1]['hL'] if u<self.module['PRISE'] else duo[1][1]['hR']
                centre=np.asarray(main['objet_monde'])
                np.testing.assert_allclose(centre,xyz[1]-(.045,0,0),atol=1e-7)
                if u<=self.module['PRISE']:
                    np.testing.assert_allclose(centre,xyz[0]+(.045,0,0),atol=1e-7)
                else:
                    self.assertGreaterEqual(np.linalg.norm(xyz[0]-xyz[1]),.089)
                self.assertNotIn('big',main)
                taille=f.T[porteur[0]].size*main.get('objet_echelle',1)
                self.assertAlmostEqual(taille,f.T['toi'].size)


if __name__ == '__main__':
    unittest.main()
