"""Régression audio hors ligne. Lancer python3 -B -m unittest discover -s scripts/tests."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import numpy as np

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
from engine import voice
from nettoyer_voix import montage, tempo, SR


def note(frequence=440, duree=.6):
    return .2 * np.sin(np.arange(round(SR*duree)) * (2*np.pi*frequence/SR))


def silence(duree):
    return np.zeros(round(SR*duree))


class Voix(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.d = Path(dossier.name)
        self.source = self.d / 'original.wav'
        self.x = np.concatenate([note(), silence(.8), note(330), silence(.5), note(880)])
        self.source.write_bytes(voice.wav(self.x, SR))
        self.stereo = np.column_stack([self.x, self.x]).astype('f4')
        self.sortie = str(self.d / 'voix')

    def test_montage(self):
        # La toute première pause est écourtée. L'intervalle suivant doit encore
        # correspondre à la même phrase malgré les 680 ms retirées en amont.
        blocs, sec = montage(self.stereo, [(1.4, 1.8), (1.7, 2.2)])
        self.assertEqual([p for _, p in blocs], [False, True, False])
        self.assertAlmostEqual(sec, 1.92)
        np.testing.assert_array_equal(blocs[1][0], self.stereo[round(SR*1.4):round(SR*2.5)])
        resultat = list(tempo(blocs, 1.25))
        self.assertLess(len(resultat[0]), len(blocs[0][0]))
        np.testing.assert_array_equal(resultat[1], blocs[1][0])

    def test_hors_piste(self):
        with self.assertRaisesRegex(ValueError, 'hors de la piste'):
            montage(self.stereo, [(1.4, 60)])

    def test_cli_et_duree(self):
        fin = self.d/'sortie.wav'
        cmd = [sys.executable, '-B', str(SCRIPTS/'histoire.py'), 'nettoyer', str(self.source),
               str(fin), '--proteger', '.8:1.0', '--proteger', '1.6:1.8', '--vitesse', '1.2']
        subprocess.run(cmd, check=True)
        y = voice.decode(fin, sr=SR)
        self.assertTrue(np.isfinite(y).all())
        self.assertLess(np.abs(y).max(), .82)
        self.assertAlmostEqual(len(y)/SR, (3.1-.38-1.)/1.2+1., delta=.07)
        self.assertTrue(np.all(np.abs(y[round(.58*SR):round(1.23*SR)]) < .001))

    def test_jeu(self):
        self.assertEqual(voice.options_jeu(dict(jeu='suspense', gap=.7)), dict(gap=.7, speed=1.12))
        lignes = [('a', 'Tiens.', dict(jeu='action')), ('b', 'Merci.', dict(jeu='emotion'))]
        with patch.object(voice, 'say', return_value=note()) as synthese:
            t = voice.lay(lignes, self.sortie, d=self.d)
        self.assertEqual(synthese.call_args_list[0].kwargs['speed'], 1.25)
        self.assertEqual(synthese.call_args_list[1].kwargs['speed'], 1.03)
        self.assertAlmostEqual(t['b'][0] - t['a'][1], .55)

    def test_cache_et_alignement(self):
        lignes = [('a', 'Ah.'), ('b', 'Oui.'), ('c', 'Oh.')]
        with patch.object(voice, 'fetch', side_effect=OSError("hors ligne")):
            t = voice.lay(lignes, self.sortie, self.source, self.d)
            with patch.object(voice, 'PROTEGER', [(.7, .95)]):
                p = voice.lay(lignes, self.sortie, self.source, self.d)
                with patch.object(voice.subprocess, 'run', side_effect=AssertionError("cache ignoré")):
                    voice.rapide(self.source, 3, self.d)
        self.assertAlmostEqual(p['b'][0] - t['b'][0], .68, delta=.03)
        info = json.loads((self.d/'voix.json').read_text())
        self.assertEqual(info['lines'], p)
        self.assertEqual(info['words'][1][2:], p['b'])
        self.assertTrue(all(v == 0 for v in info['env'][45:72]))

    def test_plusieurs_voix(self):
        lignes = [('s1', 'Attends.', dict(qui='soeur')), ('s2', 'Quoi ?', dict(jeu='suspense'))]
        mp3 = {'soeur': self.source, 'narrateur': self.source}
        with patch.object(voice, 'RAPIDE', False), patch.object(voice, 'align', return_value=[[.2, .4, 0.]]):
            p = voice.lay(lignes, self.sortie, mp3, self.d)
        self.assertAlmostEqual(p['s2'][0] - p['s1'][1], .38)

    def test_ordre(self):
        deux = self.d/'deux.wav'
        deux.write_bytes(voice.wav(note(550), SR))
        avant = Path(voice._parties([self.source, deux], self.d)).read_bytes()
        apres = Path(voice._parties([deux, self.source], self.d)).read_bytes()
        self.assertNotEqual(avant, apres)


if __name__ == '__main__':
    unittest.main()
