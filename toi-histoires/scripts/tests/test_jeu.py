"""Vérifications du jeu et des contacts 3D, sans lancer le rendu."""
import math
from pathlib import Path
import sys
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from engine.moves import reaction, ancre, contact, debout, desespoir
from engine.toon import Toon, face, Rz
from engine.distribution import distribution


class Jeu(unittest.TestCase):
    def test_ordre_et_retour(self):
        base = debout(0)
        def jeu(t):
            return reaction(t, (.85,-.4), 'surpris', debut=.1, retard=.16, hesitation=.15,
                            duree=.3, retour=1.1, pose=base)
        self.assertEqual(jeu(.1), (base, face()))
        pose, f = jeu(.17)
        self.assertEqual(pose['head'], base['head'])
        self.assertGreater(f['look'][0], .5)
        self.assertEqual(f['eyes'], 'dot')
        pose, f = jeu(.39)
        self.assertLess(pose['head'][0], base['head'][0])
        self.assertGreater(pose['head'][1], base['head'][1])
        self.assertEqual(pose['lean'], 0.)
        self.assertGreater(f['brow2'][0], f['brow'][0])
        pose, f = jeu(.75)
        self.assertLess(pose['lean'], 0.)
        self.assertGreater(pose['twist'], base['twist'])
        self.assertEqual(f['eyes'], 'wide')
        self.assertEqual(jeu(.75), jeu(1.1))
        self.assertEqual(jeu(1.45), (base, face()))
        self.assertEqual(base, debout(0))

    def test_entrees_et_intensite(self):
        self.assertEqual(reaction(.2, (0,0), avant='timide', intensite=0.),
                         (debout(.2), face('timide')))
        _, f = reaction(.7, (-3,10), face('fier', k=.4), avant=face('peur'))
        self.assertAlmostEqual(f['k'], .4)
        self.assertEqual(f['look'], (-.65,.65))
        for option in (dict(duree=0.), dict(hesitation=-.1), dict(retour=.02),
                       dict(intensite=float('nan'))):
            with self.assertRaises(ValueError):
                reaction(0., (1,0), **option)

    def test_manche_mobile(self):
        troupe = distribution('blanc','toi','soeur','soeur_1826')
        pa, pb, cap = (-.24,0), (.24,-.03), math.pi
        for nom in ('soeur','soeur_1826'):
            a,b = troupe['toi'], troupe[nom]
            for t in np.arange(61)/30:
                qa,_ = reaction(t,(.9,.75),'surpris',debut=.77,retard=.14,hesitation=.1,retour=1.55)
                qb,_ = reaction(t,(-.82,.18),'pense',debut=.10)
                cible = ancre(a,qa,pa,cap,'L',manche=.20)
                qb = contact(b,qb,pb,cap,'R',cible,(t-.40)/.32)
                if t >= .72:
                    np.testing.assert_allclose(ancre(b,qb,pb,cap,'R'), cible, atol=1e-7)
                    self.assertEqual(qb['hR']['hand'], 'hold')

    def test_pivot_et_transfert(self):
        p, pos, cap = Toon('h',size=.72), (.51,.8,.06), .67
        q = dict(desespoir(.2), roll=-.18, pivot=(.08,0,.8), tilt=.26, squash=.95)
        j = p.bones(q,pos,cap)
        objectif = j['w']((.22,.17,.87))
        ancien = ancre(p,q,pos,cap,'R')
        self.assertEqual(contact(p,q,pos,cap,'R',objectif,0), q)
        for k in np.linspace(0,1,41):
            pose = contact(p,q,pos,cap,'R',objectif,k,arc=.03)
            u = k*k*(3-2*k)
            attendu = (1-u)*ancien + u*objectif + (0,0,.12*u*(1-u))
            np.testing.assert_allclose(ancre(p,pose,pos,cap,'R'), attendu, atol=2e-8)
        self.assertEqual(q['hR']['from'], 'head')
        self.assertNotIn('from',pose['hR'])

    def test_ancre_et_limite(self):
        p, pos, cap = Toon(size=.8), (0,0), .75
        cible = (.01,.2,.7)
        q = {'hR':dict(world=cible)}
        decal = (.06,0,.1)
        np.testing.assert_allclose(ancre(p,q,pos,cap,'R',decal), cible+.8*(Rz(cap)@decal))
        with self.assertRaisesRegex(ValueError,'Rapprocher'):
            contact(p,q,pos,cap,'R',(5,0,1),1.)
        limite = contact(p,q,pos,cap,'R',(5,0,1),1.,strict=False)
        self.assertNotIn('world', limite['hR'])
        self.assertLess(np.linalg.norm(ancre(p,limite,pos,cap,'R')),1.5)
        with self.assertRaises(ValueError):
            ancre(p,q,pos,cap,'G')
        with self.assertRaises(ValueError):
            contact(p,q,pos,cap,'R',(1,2),0)
        with self.assertRaises(ValueError):
            ancre(p,q,pos,cap,'R',manche=-.2)


if __name__ == '__main__':
    unittest.main()
