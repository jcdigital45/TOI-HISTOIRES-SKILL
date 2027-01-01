"""Contrôle du récit et des raccords. Aucun moteur de dessin requis."""
import json
import sys
import tempfile
import unittest
from types import SimpleNamespace
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
from engine.continuite import verifier_arc, verifier_parties


class Continuite(unittest.TestCase):
    def setUp(self):
        self.arc=json.loads((ROOT/'exemples/pas-touche/arc.json').read_text(encoding='utf8'))
        d=tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.d=Path(d.name)

    def partie(self,couleur='orange',cle='L',fin=4.):
        class Histoire:
            def __init__(self):
                self.T={'toi':SimpleNamespace(top_col=couleur)}
            cuts=[('a',4.)]
            END=fin
            def a(self): pass
        return SimpleNamespace(Histoire=Histoire, LINES=[('n','Ta sœur attend.')],
                               TENUES={'a':'Elle attend son signal.'},
                               RACCORD_DEBUT={'cookie':cle},RACCORD_FIN={'cookie':cle})

    def test_arc(self):
        self.assertFalse(verifier_arc(self.arc).erreurs)
        self.arc['sequences'][-1]['reprend']=['baguette']
        erreurs=verifier_arc(self.arc).erreurs
        self.assertTrue(any('sans préparation' in e for e in erreurs))
        self.assertTrue(any('sans retour' in e for e in erreurs))

    def test_tournant_et_cout(self):
        self.arc['sequences'][-2].pop('cout')
        self.arc['sequences'][1]['fin']=20
        self.arc['sequences'][3]['etape']='scene'
        self.assertGreaterEqual(len(verifier_arc(self.arc).erreurs),3)

    def test_changement_costume_et_raccord(self):
        p=self.partie()
        self.assertFalse(verifier_parties([(self.d,p),(self.d,p)]).erreurs)
        r=verifier_parties([(self.d,p),(self.d,self.partie('bleu','R'))])
        self.assertEqual(len(r.erreurs),2)
        self.assertTrue(any('top_col' in e for e in r.erreurs))

    def test_noir_intermediaire(self):
        p=self.partie(fin=4.4)
        self.assertFalse(verifier_parties([(self.d,p)]).erreurs)
        self.assertEqual(len(verifier_parties([(self.d,p),(self.d,p)]).erreurs),1)

    def test_tenue_et_voix(self):
        p=self.partie()
        (self.d/'voix.json').write_text(json.dumps({'lines':{'n':[0.,4.5]}}))
        b=verifier_parties([(self.d,p)])
        self.assertTrue(any('coupée' in e for e in b.erreurs))
        self.assertFalse(b.avis)
        p.TENUES={}
        self.assertTrue(verifier_parties([(self.d,p)]).avis)

    def test_replique_a_cheval(self):
        p=self.partie(fin=6.)
        p.Histoire.cuts.append(('b',6.))
        p.Histoire.b=p.Histoire.a
        p.LINES=[('n','Ton tour.',{'plan':'a'})]
        (self.d/'voix.json').write_text(json.dumps({'lines':{'n':[3.,5.]}}))
        b=verifier_parties([(self.d,p)])
        self.assertFalse(b.erreurs)
        self.assertTrue(any('dépasse le plan' in e for e in b.avis))

    def test_changement_de_texte(self):
        (self.d/'voix.json').write_text(json.dumps({'lines':{'n':[0.,2.]},'words':[['n','Avant',0.,2.]]}))
        b=verifier_parties([(self.d,self.partie())])
        self.assertTrue(any('texte a changé' in e for e in b.erreurs))

if __name__=='__main__':
    unittest.main()
