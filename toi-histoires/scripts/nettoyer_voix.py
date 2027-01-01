#!/usr/bin/env python3
"""Resserre une voix hors des passages de jeu conservés au rythme original."""
import argparse
import re
import subprocess as sp
import tempfile
from pathlib import Path

import numpy as np
from engine.sound import ff

SR = 44100
FF = ff()
PCM = ['-f', 'f32le', '-ar', str(SR), '-ac', '2']


def intervalle(texte):
    try:
        debut, fin = map(float, texte.split(':'))
        if 0 <= debut < fin < float('inf'):
            return debut, fin
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("Indiquer deux secondes croissantes, par exemple 2.4:3.2")


def fusion(plages):
    """Réunir les zones de protection adjacentes ou superposées."""
    resultat = []
    for a, b in sorted(plages):
        if resultat and a <= resultat[-1][1]:
            a, fin = resultat.pop()
            b = max(fin, b)
        resultat.append((a, b))
    return resultat


def silences(x, seuil):
    w = SR // 100
    n = len(x) // w
    if n < 20:
        raise ValueError("Fichier audio vide ou trop court.")
    rms = np.sqrt(np.mean(np.square(x[:n*w].reshape(n, -1)), axis=1))
    if not np.isfinite(rms).all() or rms.max() < 1e-7:
        raise ValueError("Aucun son exploitable dans cet enregistrement.")
    db = 20 * np.log10(rms + 1e-9)
    fond, voix, fort = np.percentile(db.clip(-90), [5, 80, 99])
    if voix <= fond + 2:
        voix = max(voix, fort)
    if seuil is None:
        seuil = np.clip(fond + .45 * (voix - fond), voix - 32, voix - 16)
    print(f'fond {fond:.0f} dB, voix {voix:.0f} dB, seuil {seuil:.0f} dB')
    bords = np.flatnonzero(np.diff(np.r_[False, db < seuil, False]))
    return [(int(i*w), int(j*w) if j < n else len(x)) for i, j in bords.reshape(-1, 2)]


def montage(x, proteger=(), seuil=None, pause=.18, garde=.12):
    """Retourner les sons à traiter, les pauses à préserver et les durées comptables.

    Considérer toute pause touchée par une protection comme volontaire, même
    quand ses bornes sont données de façon approximative.
    """
    zones = []
    for a, b in proteger:
        i, j = round(a * SR), round(b * SR)
        if not 0 <= i < j <= len(x):
            raise ValueError(f"Zone protégée {a}:{b} hors de la piste de {len(x)/SR:.3f} s.")
        zones.append((i, j))
    zones = fusion(zones)
    coupes, longues = [], []
    for a, b in silences(x, seuil):
        if any(deb < b and fin > a for deb, fin in zones):
            longues.append((a, b))
            continue
        bord = a == 0 or b == len(x)
        keep = round((.15 if bord else garde) * SR)
        if b-a <= keep or (not bord and b-a < pause*SR):
            continue
        gauche = 0 if a == 0 else keep if b == len(x) else keep // 2
        coupes.append((a + gauche, b - (keep - gauche)))

    # Toutes les positions restent en échantillons de la source jusqu'au découpage.
    zones = fusion(zones + longues)
    morceaux = []
    pos = 0
    for a, b in coupes + [(len(x), len(x))]:
        if a > pos:
            g = x[pos:a].copy()
            f = min(round(SR*.015), len(g)//2)
            if f:
                r = np.linspace(0, 1, f, dtype=np.float32)[:, None]
                if pos:
                    g[:f] *= r
                if a < len(x):
                    g[-f:] *= r[::-1]
            morceaux.append(g)
        pos = b
    if not morceaux:
        raise ValueError("Aucune voix détectée. Vérifier le seuil de silence.")
    y = np.concatenate(morceaux)
    print(f'{len(coupes)} pauses raccourcies, {len(longues)} préservées, {len(x)/SR:.2f} s → {len(y)/SR:.2f} s')
    blocs = []
    pos = 0
    for a, b in zones:
        decalage = sum(j-i for i, j in coupes if j <= a)
        a, b = a-decalage, b-decalage
        if a > pos:
            blocs.append((y[pos:a], False))
        blocs.append((y[a:b], True))
        pos = b
    if pos < len(y):
        blocs.append((y[pos:], False))
    # Ne jamais accélérer le reste de la voix pour compenser une pause volontaire.
    secondes = (len(y) - sum(b-a for a, b in longues)) / SR
    return blocs, secondes


def tempo(blocs, vitesse):
    """Appliquer atempo aux seules portions libres. Les autres gardent chaque échantillon."""
    for x, fixe in blocs:
        if fixe or vitesse == 1 or len(x) < .06*SR:
            yield x
            continue
        sortie = sp.run([FF, '-v', 'error', *PCM, '-i', '-', '-af', f'atempo={vitesse:.6f}',
                         *PCM, '-'], input=x.tobytes(), stdout=sp.PIPE, check=True).stdout
        y = np.frombuffer(sortie, 'f4').reshape(-1, 2).copy()
        if not len(y):
            yield x
            continue
        # Rejoindre les échantillons d'origine sur 5 ms de chaque côté.
        # La frontière peut tomber au milieu d'une syllabe protégée.
        n = min(len(y)//2, round(.005*SR))
        if n:
            k = np.linspace(0, 1, n, dtype='f4')[:, None]
            y[:n] = (1-k)*x[:n] + k*y[:n]
            y[-n:] = k*x[-n:] + (1-k)*y[-n:]
        yield y


def mesure(f):
    t = sp.run([FF, '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128=peak=true:framelog=quiet',
                '-f', 'null', '-'], capture_output=True, text=True, check=True).stderr
    return (float(re.findall(r'I:\s+(-?[\d.]+) LUFS', t)[-1]),
            float(re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', t)[-1]))


def normaliser(y, sortie, cible):
    with tempfile.TemporaryDirectory() as d:
        t, u = Path(d)/'v.wav', Path(d)/'u.wav'
        sp.run([FF, '-y', '-v', 'error', *PCM, '-i', '-', '-c:a', 'pcm_f32le', t],
               input=y.tobytes(), check=True)
        niveau = mesure(t)[0]
        # La mesure intégrée EBU n'est pas définie avant le premier bloc de 400 ms.
        gain = cible - niveau + .2 if niveau > -70 else 0.
        for _ in range(3):
            filtre = (f'highpass=f=70,volume={gain:.2f}dB,'
                      'alimiter=limit=0.79:attack=5:release=50:level=disabled:latency=1')
            sp.run([FF, '-y', '-v', 'error', '-i', t, '-af', filtre,
                    '-ar', str(SR), '-c:a', 'pcm_f32le', u], check=True)
            niveau = mesure(u)[0]
            if niveau <= -70 or abs(niveau-cible) < .3:
                break
            gain += cible - niveau
        codec = ['-c:a', 'pcm_s16le'] if sortie.lower().endswith('.wav') else ['-c:a', 'libmp3lame', '-q:a', '2']
        sp.run([FF, '-y', '-v', 'error', '-i', u, *codec, sortie], check=True)
    return gain


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('entree')
    p.add_argument('sortie')
    p.add_argument('--seuil', type=float)
    p.add_argument('--pause', type=float, default=.18)
    p.add_argument('--garde', type=float, default=.12)
    p.add_argument('--proteger', action='append', type=intervalle, default=[], metavar='DEBUT:FIN',
                   help='secondes de la source, sans coupe ni accélération (répétable)')
    p.add_argument('--script')
    p.add_argument('--mots', type=int)
    p.add_argument('--rythme', type=float, default=200, help='mots/min hors silences protégés')
    p.add_argument('--vitesse', type=float)
    p.add_argument('--lufs', type=float, default=-16)
    a = p.parse_args()
    if not 0 < a.rythme < float('inf') or a.vitesse is not None and not .5 <= a.vitesse <= 100:
        p.error('Rythme positif et vitesse comprise entre 0.5 et 100.')
    if min(a.pause, a.garde, a.mots or 0) < 0:
        p.error('Les durées et le nombre de mots doivent être positifs ou nuls.')
    if Path(a.entree).resolve() == Path(a.sortie).resolve():
        p.error('Choisir une sortie distincte de la piste source.')
    raw = sp.run([FF, '-v', 'error', '-i', a.entree, '-vn', *PCM, '-'],
                 stdout=sp.PIPE, check=True).stdout
    try:
        blocs, duree = montage(np.frombuffer(raw, 'f4').reshape(-1, 2),
                               a.proteger, a.seuil, a.pause, a.garde)
    except ValueError as exc:
        p.error(str(exc))
    mots = a.mots or 0
    if not mots and a.script:
        mots = sum(any(ch.isalnum() for ch in m) for m in Path(a.script).read_text(encoding='utf8').split())
    vitesse = a.vitesse or (float(np.clip(a.rythme * duree / (60*mots), 1, 1.25)) if mots else 1.)
    print(f'vitesse hors zones protégées x{vitesse:.2f}')
    del raw
    y = np.concatenate(list(tempo(blocs, vitesse)))
    gain = normaliser(y, a.sortie, a.lufs)
    niveau, pic = mesure(a.sortie)
    print(f'durée finale {len(y)/SR:.2f} s, gain {gain:+.1f} dB, résultat {niveau:.1f} LUFS, crête {pic:.1f} dBFS')


if __name__ == '__main__':
    main()
