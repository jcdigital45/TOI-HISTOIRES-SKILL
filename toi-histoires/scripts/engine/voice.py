"""Voix : le MP3 de l'utilisateur (rendu rapide, mots retrouvés automatiquement) ou une voix française de brouillon."""
import os,re,json,sys,subprocess,tarfile,unicodedata,urllib.request,hashlib,wave,numpy as np
from pathlib import Path
import tempfile
from .native import CACHE
from .sound import R,decode
KURL='https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_0.tar.bz2'
VOICES=dict(femme=30,homme={36:.65,30:.35},homme2={29:.65,30:.35},femme2={35:.6,30:.4})      # Kokoro 82M (Apache-2.0) ; 30 = voix française, les autres sont des mélanges
def fetch(url,want,d,say=print):
    """download an archive once and keep only the wanted files"""
    os.makedirs(d,exist_ok=True)
    if all(os.path.exists(os.path.join(d,w)) for w in want):return d
    tmp=os.path.join(d,'dl.tar.bz2');say(f'  download: {url.split("/")[-1]} (une seule fois)')
    if subprocess.run(['curl','-fsSL','--retry','3','-C','-','-m','560','-o',tmp,url]).returncode:urllib.request.urlretrieve(url,tmp)
    with tarfile.open(tmp) as z:
        for k in z:
            b=os.path.basename(k.name)
            if b in want and k.isfile():
                with z.extractfile(k) as a,open(os.path.join(d,b+'.part'),'wb') as f:
                    while(q:=a.read(1<<20)):f.write(q)
                os.replace(os.path.join(d,b+'.part'),os.path.join(d,b))
    os.remove(tmp);return d
def kokoro():return fetch(KURL,('model.onnx','voices.bin','tokens.txt'),os.path.join(CACHE,'kokoro'))
_k=None
def nombres(t):
    """10 000 -> 10000, pour ne pas couper le nombre en deux mots"""
    return re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))','',t)
def oral(w):
    """mot tel qu'il est prononcé : 25 -> vingt-cinq"""
    w=w.replace('%',' pour cent')
    if not re.search(r'\d',w):return w
    from num2words import num2words
    return re.sub(r'\d+',lambda m:num2words(int(m[0]),lang='fr'),w)
def say(text,voice='femme',speed=1.2,pitch=1.,lang='fr'):
    """text -> 48 kHz array. voice: a name, a number or a mix like {'femme':.6,'femme2':.4}. pitch .9 = deeper"""
    global _k
    if _k is None:
        import onnxruntime as ort
        try:
            from piper_tts.phonemize_espeak import EspeakPhonemizer
        except ImportError:
            from piper.phonemize_espeak import EspeakPhonemizer
        d=kokoro();tok={}
        for l in open(d+'/tokens.txt',encoding='utf8').read().split('\n'):
            if l:k,v=l.rsplit(' ',1);tok[k if k else ' ']=int(v)
        o=ort.SessionOptions();o.log_severity_level=3;_k=(ort.InferenceSession(d+'/model.onnx',o,providers=['CPUExecutionProvider']),np.fromfile(d+'/voices.bin','f4').reshape(-1,510,256),tok,EspeakPhonemizer())
    s,V,tok,ph=_k;text=oral(nombres(text)) if lang=='fr' else text;mix=VOICES[voice] if isinstance(voice,str) and isinstance(VOICES.get(voice),dict) else {voice:1.} if not isinstance(voice,dict) else voice;st=sum(w*V[VOICES.get(q,q)] for q,w in mix.items())/sum(mix.values());p=''.join(''.join(q) for q in ph.phonemize(lang,text));p=unicodedata.normalize('NFC',p);p=''.join(c if c in tok else unicodedata.normalize('NFD',c) for c in p);ids=[tok[c] for c in p if c in tok][:500]
    n=[i.name for i in s.get_inputs()];a=s.run(None,{n[0]:np.array([[0,*ids,0]],'i8'),n[1]:st[len(ids)][None].astype('f4'),n[2]:np.array([speed/pitch],'f4')})[0].ravel();i=np.flatnonzero(np.abs(a)>.012);a=a[max(0,i[0]-300):i[-1]+1200];m=int(len(a)*R/24000/pitch);return np.interp(np.linspace(0,len(a)-1,m),np.arange(len(a)),a)/np.abs(a).max()*.85
EQ='highpass=f=70,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=350:t=q:w=1.2:g=-1.5,equalizer=f=3400:t=q:w=1.1:g=2.5,equalizer=f=9000:t=h:w=3000:g=1.5,acompressor=threshold=-20dB:ratio=3.2:attack=6:release=90:makeup=2'
def tone(x):
    """broadcast tone and even level"""
    y = decode(wav(x), EQ)
    active = y[np.abs(y) > .02]
    if not len(active):
        raise ValueError("Aucune voix exploitable dans cette prise.")
    return y / np.sqrt(np.mean(active**2)) * .168
def wav(x,sr=R):
    import io;b=io.BytesIO();w=wave.open(b,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close();return b.getvalue()
def words(t):return [w for w in re.split(r'\s+',nombres(t or '')) if re.search(r'\w',w)]
def syl(w):return max(1,len(re.findall(r'[\u0905-\u0914\u0960\u0961\u0915-\u0939\u0958-\u095f]',w))-len(re.findall('\u094d',w))+len(re.findall(r'\d',w))*2) if re.search(r'[\u0900-\u097f]',w) else max(1,len(re.findall(r'[aeiouyàâéèêëîïôùûüœ]+',oral(w).lower()))+len(re.findall(r'\d',w))*2)
RAPIDE = True  # False conserve le minutage du MP3
RYTHME = 200
PROTEGER = ()  # [(début, fin)] en secondes de la source ou {qui: [(début, fin)]}
JEU = {'action': (.08, 1.25), 'suspense': (.38, 1.12), 'emotion': (.55, 1.03)}


def options_jeu(options):
    """Les réglages explicites de la réplique gardent la priorité."""
    o = dict(options)
    o.pop('plan', None)  # vérification de montage uniquement
    jeu = o.pop('jeu', None)
    if jeu is not None:
        if jeu not in JEU:
            raise ValueError(f"Jeu {jeu!r} inconnu. Choisir parmi {', '.join(JEU)}.")
        gap, speed = JEU[jeu]
        o.setdefault('gap', gap)
        o.setdefault('speed', speed)
    return o


def _signature(fichiers, reglages):
    # Calculer une empreinte par fichier, dans l'ordre. Un remplacement ou un
    # réagencement de pistes peut conserver toutes les dates de modification.
    empreintes = []
    for f in fichiers:
        h = hashlib.sha256()
        with open(f, 'rb') as stream:
            for bloc in iter(lambda: stream.read(1 << 20), b''):
                h.update(bloc)
        empreintes.append(h.hexdigest())
    return json.dumps([empreintes, reglages], ensure_ascii=False, sort_keys=True)


def _cache_wav(dest, cle, produire):
    meta = dest.with_suffix('.cache.json')
    if dest.exists() and meta.exists() and meta.read_text(encoding='utf8') == cle:
        return str(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as d:
        wav_tmp = Path(d) / dest.name
        produire(wav_tmp)
        wav_tmp.replace(dest)
        cle_tmp = Path(d) / meta.name
        cle_tmp.write_text(cle, encoding='utf8')
        cle_tmp.replace(meta)
    return str(dest)


def rapide(mp3, n, d='.', personnage=None):
    script = Path(__file__).resolve().parents[1] / 'nettoyer_voix.py'
    dest = Path(d) / 'voix_rapide.wav'
    if Path(mp3).resolve() == dest.resolve():
        raise ValueError("La source correspond au fichier de sortie. Utiliser voice.RAPIDE=False.")
    plages = PROTEGER
    if isinstance(plages, dict):
        if personnage is None:
            raise ValueError("Pour une piste unique, fournir une liste de couples dans voice.PROTEGER.")
        plages = plages.get(personnage, ())
    elif personnage is not None and plages:
        raise ValueError("Avec plusieurs personnages, indiquer leurs noms dans voice.PROTEGER.")
    args = ['--mots', str(n), '--rythme', str(RYTHME)]
    if n < 8:
        args.extend(['--vitesse', '1'])
    for debut, fin in plages:
        args.extend(['--proteger', f'{debut}:{fin}'])
    cle = _signature([mp3, script], args)
    def produire(tmp):
        subprocess.run([sys.executable, script, mp3, tmp, *args], check=True)
    return _cache_wav(dest, cle, produire)


def _parties(fichiers, d):
    # Les positions de protection incluent 0,20 s de raccord par partie.
    cle = _signature(fichiers, [R, 'parties-v1'])
    def produire(tmp):
        pistes = []
        for nom in fichiers:
            x = decode(nom)
            pistes.extend([x / max(1e-6, np.abs(x).max()) * .9, np.zeros(R//5)])
        tmp.write_bytes(wav(np.concatenate(pistes)))
    return _cache_wav(Path(d) / 'voix_parties.wav', cle, produire)


def _prise(f):
    x = decode(f)
    return tone(x / max(1e-6, np.abs(x).max()) * .85)


def _assembler(prises):
    fin = max((a + len(x)/R for a, x in prises), default=0.)
    y = np.zeros(int((fin + .5) * R))
    for a, x in prises:
        if a < 0:
            raise ValueError("Une réplique commence avant le début de la piste.")
        p = int(a * R)
        y[p:p+len(x)] += x
    return y


def qui(o):return (o[0] if o else {}).get('qui','narrateur')
def par_personnage(lines,mp3,d,offset,T,W):
    """un MP3 par personnage : chaque fichier est nettoyé, découpé phrase par phrase, puis tout est remis dans l'ordre de LINES"""
    if isinstance(PROTEGER, dict) and set(PROTEGER)-set(mp3) and RAPIDE:
        raise ValueError("Personnage inconnu dans voice.PROTEGER.")
    P={};manque=sorted({qui(o) for _,_,*o in lines}-set(mp3))
    if manque:raise SystemExit('Voix manquante pour : '+', '.join(manque)+". Ajoute le fichier dans MP3 ou corrige `qui` dans LINES.")
    for nom,f in mp3.items():
        L=[(i,t) for i,t,*o in lines if qui(o)==nom]
        if not L:print(f'  {nom} : aucune phrase dans LINES, fichier ignoré');continue
        if RAPIDE:
            e=os.path.join(d,'voix_'+re.sub(r'\W+','_',nom));os.makedirs(e,exist_ok=True);f=rapide(f,sum(len(words(t)) for _,t in L),e,nom)
        x=decode(f,sr=16000);z=_prise(f);r=align(x,[w for _,t in L for w in words(t)],[oral(w) for _,t in L for w in words(t)]);k=0;B=[]
        for i,t in L:n=len(words(t));B.append((i,r[k:k+n]));k+=n
        for j,(i,q) in enumerate(B):
            a = max(0, q[0][0]-.05, (B[j-1][1][-1][1]+q[0][0])/2 if j else 0)
            b = min(len(x)/16000, q[-1][1]+.10, (q[-1][1]+B[j+1][1][0][0])/2 if j+1<len(B) else 1e9)
            c = z[int(a*R):int(b*R)].copy()
            n = min(240, len(c)//2)
            if not n:
                raise ValueError(f"Impossible de caler la réplique {i}. Vérifier les mots et la piste.")
            c[:n] *= np.linspace(0,1,n)
            c[-n:] *= np.linspace(1,0,n)
            P[i] = (c, [(u-a,v-a) for u,v,*_ in q])
    t = fin_parole = offset
    S = []
    for i, tx, *o in lines:
        options = options_jeu(o[0] if o else {})
        c, q = P[i]
        if options.get('at') is not None:
            t = options['at']
        elif 'gap' in options:
            t = max(0., fin_parole + options['gap'] - q[0][0])
        else:
            t += .07
        S.append((t, c))
        fin_parole = t + q[-1][1]
        T[i] = [round(t+q[0][0], 3), round(fin_parole, 3)]
        W += [[i, w, round(t+u, 3), round(t+v, 3)] for w, (u, v) in zip(words(tx), q)]
        t += len(c)/R
    return _assembler(S)


def lay(lines,out,mp3=None,d='.',offset=0.):
    """lines: [(id, text, options)]. options: gap (silence before), at (exact start), voice, speed, pitch, lang.
    Saves the voice track and a table of when every line and word is spoken."""
    T={};W=[]
    lines = list(lines)
    out = os.fspath(out)
    if not lines or any(not words(t) for _, t, *_ in lines):
        raise ValueError("Indiquer une réplique par ligne, avec au moins un mot. Pour le silence, utiliser gap.")
    ids = [i for i,*_ in lines]
    if any(not isinstance(i,str) or not i.strip() or '/' in i or chr(92) in i for i in ids):
        raise ValueError("Indiquer pour chaque réplique un nom court sans séparateur de chemin.")
    if any(not words(t) for i,t,*_ in lines):
        raise ValueError("Une réplique doit contenir des mots. Utiliser gap pour un silence.")
    if len(set(ids)) != len(ids):
        raise ValueError("Chaque réplique doit avoir un identifiant unique.")
    if isinstance(mp3, (list, tuple)):
        if not mp3:
            raise ValueError("La liste des prises est vide.")
        mp3 = _parties(mp3, d)
    if isinstance(mp3,dict):y=par_personnage(lines,mp3,d,offset,T,W)
    elif mp3:
        if any(o and 'jeu' in o[0] for _,_,*o in lines):
            print("Piste unique : jeu n'a pas d'effet. Utiliser voice.PROTEGER pour préserver une pause enregistrée.")
        if RAPIDE:mp3=rapide(mp3,sum(len(words(t)) for _,t,*_ in lines),d)
        x=decode(mp3,sr=16000);r=align(x,[w for _,t,*_ in lines for w in words(t)],[oral(w) for _,t,*_ in lines for w in words(t)]);y=np.concatenate([np.zeros(int(offset*R)),_prise(mp3)]);k=0
        for i,t,*_ in lines:
            ws=words(t);q=r[k:k+len(ws)];k+=len(ws);T[i]=[round(q[0][0]+offset,3),round(q[-1][1]+offset,3)];W+=[[i,w,round(a+offset,3),round(b+offset,3)] for w,(a,b,*_) in zip(ws,q)]
    else:
        c=os.path.join(d,'voix');os.makedirs(c,exist_ok=True);t=offset;L=[]
        for i,tx,*o in lines:
            o=options_jeu(o[0] if o else {});o.pop('qui',0);o.pop('emotion',0);gap=o.pop('gap',.12);at=o.pop('at',None);key=hashlib.sha1((tx+json.dumps(o,sort_keys=True,default=str)).encode()).hexdigest()[:10];f=f'{c}/{i}-{key}.npy'
            if not os.path.exists(f):np.save(f,tone(say(tx,**o)).astype('f4'))
            x=np.load(f).astype(float);t=at if at is not None else t+gap;L.append((t,x));e=t+len(x)/R;T[i]=[round(t,3),round(e,3)];ws=words(tx);z=np.cumsum([0]+[syl(w)+(.8 if re.search(r'[,।.!?]$',w) else 0) for w in ws]);W+=[[i,w,round(t+(e-t)*z[q]/z[-1],3),round(t+(e-t)*z[q+1]/z[-1],3)] for q,w in enumerate(ws)];t=e
        y = _assembler(L)
    n = R//60
    m = len(y)//n
    e = np.sqrt((y[:m*n].reshape(m,n)**2).mean(1))
    e = np.clip(e/.17, 0, 1.2)
    np.save(out+'.npy', y.astype('f4'))
    with open(out+'.json', 'w', encoding='utf8') as stream:
        json.dump(dict(lines=T, words=W, env=[round(float(q),2) for q in e],
                       end=round(len(y)/R, 2)), stream, ensure_ascii=False)
    return T

# ------------------------------------------------------------------ when is every word spoken
AURL='https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12.tar.bz2'
def align(x16,text,spoken):
    """[[start,end,score]] for each word; a speech model first, pauses as the fallback"""
    r=None
    try:d=fetch(AURL,('model.int8.onnx','tokens.txt'),os.path.join(CACHE,'align'));r=ctc(x16,spoken,(d+'/model.int8.onnx',d+'/tokens.txt'))
    except Exception as e:print('  (modèle de calage indisponible :',str(e)[:90],') -> calage sur les silences')
    if r is None:r=by_pauses(x16,text,spoken)
    elif len(r)>3 and np.mean([q[2] for q in r])<-5.2:print('  ATTENTION : la voix ne correspond pas bien au script. Vérifie le script ou le MP3.')
    # Ne laisser aucun mot dépasser la piste ni rejoindre la réplique suivante.
    duree = len(x16) / 16000
    pas = min(.04, duree / len(r))
    for i, q in enumerate(r):
        debut = r[i-1][0] + pas if i else 0.
        q[0] = min(max(q[0], debut), duree - (len(r)-i)*pas)
    for i, q in enumerate(r):
        q[1] = min(max(q[0]+.06, q[1]), r[i+1][0] if i+1 < len(r) else duree)
    return r
def logits(x, path):
    import onnxruntime as ort
    o = ort.SessionOptions(); o.log_severity_level = 3; s = ort.InferenceSession(path, o, providers=['CPUExecutionProvider']); x = ((x - x.mean()) / (x.std() + 1e-7)).astype(np.float32); C, V, out, p = 24 * 16000, 2 * 16000, [], 0
    while p < len(x):
        a, b = max(0, p - V), min(len(x), p + C + V); y = s.run(None, {s.get_inputs()[0].name: x[a:b][None]})[0][0]; r = (b - a) / len(y); i0, i1 = round((p - a) / r), round((min(p + C, len(x)) - a) / r); out.append((y[i0:i1], p / 16000, r / 16000)); p += C
    return out

def ctc(voice16, spoken, paths):
    tok = {}
    for l in open(paths[1], encoding='utf8').read().split('\n'):
        if ' ' in l: k, v = l.rsplit(' ', 1); tok[k if k else ' '] = int(v)
    parts = logits(voice16, paths[0]); L = np.concatenate([p[0] for p in parts]); TM = np.concatenate([p[1] + (np.arange(len(p[0])) + .5) * p[2] for p in parts]); L = L - np.logaddexp.reduce(L, 1, keepdims=True)
    blank = 0; ids, own = [], []
    for wi, w in enumerate(spoken):
        g = [tok[c if c in tok else unicodedata.normalize('NFD', c)[0]] for c in unicodedata.normalize('NFC', w.lower().replace('œ', 'oe')) if re.match(r'\w', c) and (c in tok or unicodedata.normalize('NFD', c)[0] in tok)] or None
        if g is None: g = [-1]
        ids += g; own += [wi] * len(g)
        if ' ' in tok and wi < len(spoken) - 1: ids.append(tok[' ']); own.append(-1)
    n = len(ids); S = 2 * n + 1; Tn = len(L)
    if Tn < n: return None
    E = np.full((Tn, S), 0., np.float32); E[:, 0::2] = L[:, [blank]]; ia = np.array(ids); E[:, 1::2] = np.where(ia >= 0, L[:, np.maximum(ia, 0)], L.max(1, keepdims=True) - 2)
    sp = np.array([o == -1 for o in own]); dp = np.full(S, -1e9); dp[0] = E[0, 0]; dp[1] = E[0, 1]; bt = np.zeros((Tn, S), np.int8); same = np.zeros(S, bool); same[3::2] = ia[1:] == ia[:-1]
    for t in range(1, Tn):
        a = dp; b = np.concatenate([[-1e9], dp[:-1]]); c = np.concatenate([[-1e9, -1e9], dp[:-2]]); c[0::2] = -1e9; c[same] = -1e9
        m = np.stack([a, b, c]); k = m.argmax(0); bt[t] = k; dp = m[k, np.arange(S)] + E[t]
    s = S - 1 if dp[-1] > dp[-2] else S - 2; path = np.zeros(Tn, int)
    for t in range(Tn - 1, -1, -1): path[t] = s; s -= int(bt[t, s])
    res = []; own = np.array(own)
    for wi in range(len(spoken)):
        st = np.where(own == wi)[0]; f = np.where((path >= 2 * st[0] + 1) & (path <= 2 * st[-1] + 1))[0]; g = np.where((path % 2 == 1) & (path >= 2 * st[0] + 1) & (path <= 2 * st[-1] + 1))[0]
        if not len(g): return None
        res.append([TM[g[0]] - .03, TM[g[-1]] + .05, float(np.mean(E[g, path[g]]))])
    return res

def pauses(x, sr=16000):
    h = 160; r = np.sqrt(np.convolve(x ** 2, np.ones(400) / 400, 'same')[::h] + 1e-12); th = max(np.percentile(r, 15) * 2.4, np.percentile(r, 92) * .07); v = r > th; seg = []; i = 0
    while i < len(v):
        if v[i]:
            j = i
            while j < len(v) and v[j]: j += 1
            if seg and i - seg[-1][1] < 14: seg[-1][1] = j
            elif j - i > 5: seg.append([i, j])
            i = j
        else: i += 1
    return [(a / 100, b / 100) for a, b in seg] or [(0, len(x) / sr)]

def by_pauses(x, text, spoken):
    seg = pauses(x); n = len(spoken); w = np.array([syl(q) for q in spoken], float); cum = np.concatenate([[0], np.cumsum(w)]); tot = sum(b - a for a, b in seg); rate = tot / cum[-1]
    pun = [0 if re.search(r'[.!?।…]["\']?$', q) else .25 if re.search(r'[,;:—-]$', q) else 1.1 for q in text]; k = len(seg); stop = np.concatenate([[0], np.cumsum([1. if p == 0 else .25 if p == .25 else 0 for p in pun])])
    while k > n: g = min(range(k - 1), key=lambda i: seg[i + 1][0] - seg[i][1]); seg[g] = (seg[g][0], seg[g + 1][1]); seg.pop(g + 1); k -= 1
    D = np.full((k + 1, n + 1), 1e9); B = np.zeros((k + 1, n + 1), int); D[0, 0] = 0
    done = 0.
    for j in range(1, k + 1):
        done += seg[j - 1][1] - seg[j - 1][0]; gap = seg[j][0] - seg[j - 1][1] if j < k else 1.
        d = seg[j - 1][1] - seg[j - 1][0]
        for i in range(j, n - (k - j) + 1):
            e = (cum[i] - cum[:i]) * rate; c = D[j - 1, :i] + ((e - d) / (min(d, 1.2) + .35)) ** 2 * 5 + ((cum[i] * rate - done) / .8) ** 2 + (0 if j == k and i == n else pun[i - 1] * (min(gap, .6) / .3) ** 2) + .35 * (stop[i - 1] - stop[:i]); q = int(np.argmin(c)); D[j, i] = c[q]; B[j, i] = q
    cut = [n]
    for j in range(k, 0, -1): cut.append(B[j, cut[-1]])
    cut = cut[::-1]; res = []
    for j in range(k):
        a, b = seg[j]; i0, i1 = cut[j], cut[j + 1]; z = cum[i1] - cum[i0]
        for i in range(i0, i1): res.append([a + (b - a) * (cum[i] - cum[i0]) / z, a + (b - a) * (cum[i + 1] - cum[i0]) / z, 0.])
    return res
