"""Raccords du corps, appuis et passage du biscuit. Rendus de contrôle en mémoire."""
import math
from pathlib import Path
import runpy
import sys
import unittest
from unittest.mock import patch

import cv2
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
from engine.distribution import distribution
from engine.moves import trajet, marche, blend, debout, salue
from engine.render import cam, project
from engine.toon import Pen, face, draw_hand


class Anatomie(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.troupe=distribution('blanc','toi','soeur','soeur_1826','garde')
        cls.film=runpy.run_path(str(ROOT/'exemples/pas-touche/film.py'))['Histoire']()

    def test_appuis(self):
        for perso in self.troupe.values():
            for rapide,appui in ((False,.56),(True,.34)):
                for sd,start in [('L',0.),('R',.5)]:
                    for cap in (0.,1.47,math.pi):
                        empreintes=[]
                        for phase in np.linspace(start,start+appui,25):
                            q,o=trajet(perso,phase,(.2,.1,.07),cap,k=1.1,rapide=rapide)
                            j=perso.bones(q,o,cap)
                            for a in (-.055,.115):
                                contact=j['sol'+sd]+perso.size*a*j['t'+sd]
                                self.assertAlmostEqual(contact[2],.07)
                            empreintes.append(j['sol'+sd])
                        self.assertLess(np.ptp(empreintes,axis=0).max(),1e-7)

    def test_semelle_et_cheville(self):
        p=self.troupe['toi']
        for rapide in (False,True):
            for phase in np.linspace(0,1,121):
                q,o=trajet(p,phase,(-1.,0.),.54,rapide=rapide)
                j=p.bones(q,o,.54)
                for sd in 'LR':
                    semelle=j['sol'+sd]
                    f,u=j['t'+sd],j['u'+sd]
                    np.testing.assert_allclose(j['l'+sd][2],semelle+.085*p.size*u,atol=1e-8)
                    self.assertAlmostEqual(f@u,0.)
                    for a in (-.088,.205):
                        self.assertGreaterEqual((semelle+p.size*a*f)[2],-1e-7)

    def test_pas_lateral(self):
        # Un pied porte le poids pendant que l'autre se déplace.
        for sd,debut,fin in [('R',4.04,4.42),('L',4.42,4.78)]:
            points=[]
            for u in np.linspace(debut,fin,36):
                n,q,_,o,h=self.film.duo(u)[1]
                points.append(self.film.T[n].bones(q,o,h)['sol'+sd])
            self.assertLess(np.ptp(points,axis=0).max(),1e-7)

    def test_poignets_et_silhouettes(self):
        C=cam((0,-4,1.),(0,0,.73),31,660,480)
        for cap in (math.pi,math.pi*1.5,math.pi+.63):
            for q in (debout(.3),marche(.12),salue(.19)):
                actor=self.troupe['toi']
                p=Pen(660,480,2)
                with patch('engine.corps.draw_hand', wraps=draw_hand) as dessiner:
                    J=actor.draw(p,C,q,face('content'),(0,0,0),cap)['J']
                self.assertEqual(dessiner.call_count,2)
                mains=[np.array(a.args[1:3]) for a in dessiner.call_args_list]
                for sd in 'LR':
                    cible=project(C,J['a'+sd][2])[:2]
                    self.assertLess(min(np.linalg.norm(m-cible) for m in mains),1e-5)
                # Détecter un bras, une tête ou une chaussure isolés sur le calque.
                opaque=(p.array()[:,:,3]>100).astype('uint8')
                _,_,stats,_=cv2.connectedComponentsWithStats(opaque)
                self.assertEqual(sum(stats[1:,-1]>20),1)

    def test_transfert_dessine(self):
        C=cam((.014,-4.13,.716),(.025,-2.321,.642),27.2,960,540)
        ancres=[]
        for t in (3.40,3.46,3.49,3.50-1e-6,3.50,3.51,3.54,3.63):
            def marque(c,r):
                ancres.append((*c.user_to_device(0,0),*c.user_to_device(r,r)))
            for n,q,fa,o,h in self.film.duo(t):
                for sd in 'RL':
                    g=q['h'+sd]
                    if 'objet_monde' in g:g['over']=marque
                self.film.T[n].draw(Pen(960,540,2),C,q,fa,o,h)
        self.assertEqual(len(ancres),8)
        # La respiration entraîne le cookie. Mesurer la discontinuité à la prise
        # et suivre la taille orientée du motif sur toute la durée du contact.
        np.testing.assert_allclose(ancres[3],ancres[4],rtol=0,atol=.0001)
        trajectoire=np.asarray(ancres)
        axes=trajectoire[:,2:]-trajectoire[:,:2]
        self.assertLess(np.ptp(axes,axis=0).max(),.01)
        self.assertLess(np.max(np.linalg.norm(np.diff(trajectoire[:,:2],axis=0),axis=1)),.5)

    def test_transition_et_limites(self):
        a=dict(fL=dict(pitch=.23,toe=-.3),hL=dict(epaule=(0.,0.,.04)))
        b=dict(fL=dict(pitch=-.07,toe=-.1),hL=dict(epaule=(.01,0.,0.)))
        q=blend(a,b,.5)
        self.assertAlmostEqual(q['fL']['pitch'],.08)
        self.assertAlmostEqual(q['fL']['toe'],-.2)
        self.assertAlmostEqual(q['hL']['epaule'][2],.02)
        for k in (0.,-1.,float('inf'),1.4):
            with self.assertRaises(ValueError):trajet(self.troupe['toi'],1,k=k)


if __name__=='__main__':
    unittest.main()
