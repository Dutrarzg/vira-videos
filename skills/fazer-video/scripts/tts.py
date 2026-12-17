# Narração via ElevenLabs + timing por frase.
# Uso:
#   python tts.py --vozes                          -> lista as vozes da conta
#   python tts.py roteiro.txt --voz <voice_id>     -> narracao.mp3 + timing.json na pasta do roteiro
# Opções: --modelo eleven_multilingual_v2  --velocidade 1.0  --estabilidade 0.5
# A chave vem da variável de ambiente ELEVENLABS_API_KEY (no Windows também lê HKCU\Environment).
import argparse, base64, json, os, re, subprocess, sys, tempfile, urllib.request, urllib.error

API = "https://api.elevenlabs.io/v1"

def get_key():
    k = os.environ.get("ELEVENLABS_API_KEY")
    if not k and sys.platform == "win32":
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as r:
                k = winreg.QueryValueEx(r, "ELEVENLABS_API_KEY")[0]
        except OSError:
            pass
    if not k:
        sys.exit("ERRO_CHAVE: ELEVENLABS_API_KEY não configurada.")
    return k.strip()

def call(path, key, body=None):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body else None,
                                 headers={"xi-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"ERRO_API {e.code}: {e.read().decode(errors='replace')[:500]}")

def listar_vozes(key):
    d = call("/voices", key)
    for v in d.get("voices", []):
        lab = v.get("labels") or {}
        extra = ", ".join(str(x) for x in (lab.get("gender"), lab.get("accent"), lab.get("age"), lab.get("description")) if x)
        print(f"{v['voice_id']}  |  {v['name']}  |  {v.get('category','')}  |  {extra}")

SPLIT = re.compile(r'(?<=[.?!…”"])\s+')

def frases(par):
    return [s.strip() for s in SPLIT.split(par) if s.strip()]

def garantir_ffmpeg():
    """Põe no PATH as pastas do PATH do usuário/máquina (onde o winget instalou o ffmpeg)."""
    import shutil
    if shutil.which("ffprobe"): return
    if sys.platform == "win32":
        import winreg
        extra = []
        for root, sub in ((winreg.HKEY_CURRENT_USER, "Environment"),
                          (winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment")):
            try:
                with winreg.OpenKey(root, sub) as r: extra.append(os.path.expandvars(winreg.QueryValueEx(r, "Path")[0]))
            except OSError: pass
        os.environ["PATH"] = os.environ.get("PATH", "") + ";" + ";".join(extra)
    if not shutil.which("ffprobe"): sys.exit("ERRO_FFMPEG: ffmpeg/ffprobe não encontrados no PATH.")

def gerar(roteiro, voz, modelo, vel, estab):
    garantir_ffmpeg()  # antes de gastar créditos
    key = get_key()
    pasta = os.path.dirname(os.path.abspath(roteiro))
    pars = [p.strip() for p in open(roteiro, encoding="utf-8").read().split("\n") if p.strip()]
    tmp = tempfile.mkdtemp(prefix="tts_")
    partes, timing, palavras, off = [], [], [], 0.0
    for i, par in enumerate(pars):
        body = {"text": par, "model_id": modelo,
                "voice_settings": {"stability": estab, "similarity_boost": 0.75, "speed": vel}}
        # guarda a resposta na pasta do vídeo: se algo quebrar depois, rodar de novo reaproveita sem gastar crédito
        cache = os.path.join(pasta, f"_tts_{i}.json")
        chave_cache = {"text": par, "voz": voz, "modelo": modelo, "vel": vel, "estab": estab}
        d = None
        if os.path.exists(cache):
            c = json.load(open(cache, encoding="utf-8"))
            if c.get("req") == chave_cache: d = c["resp"]
        if d is None:
            d = call(f"/text-to-speech/{voz}/with-timestamps?output_format=mp3_44100_128", key, body)
            json.dump({"req": chave_cache, "resp": d}, open(cache, "w", encoding="utf-8"))
        mp3 = os.path.join(tmp, f"p{i}.mp3"); open(mp3, "wb").write(base64.b64decode(d["audio_base64"]))
        al = d.get("normalized_alignment") or d["alignment"]
        chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
        texto = "".join(chars)
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3]))
        # localiza cada frase no texto alinhado
        pos = 0; sents = frases(par); seg = []
        for s in sents:
            j = texto.find(s[:12], pos)
            if j < 0: j = pos
            k = min(len(chars) - 1, j + len(s) - 1)
            seg.append([st[j], en[k], s]); pos = k + 1
        # tempo de cada palavra (para legenda palavra a palavra)
        w0 = None
        for ci, ch in enumerate(chars + [" "]):
            if ch.strip() and w0 is None: w0 = ci
            elif not ch.strip() and w0 is not None:
                palavras.append({"t0": round(off + st[w0], 3), "t1": round(off + en[ci - 1], 3), "w": "".join(chars[w0:ci])})
                w0 = None
        for n, (a, b, s) in enumerate(seg):
            t0 = 0.0 if (i == 0 and n == 0) else a
            t1 = seg[n + 1][0] if n + 1 < len(seg) else dur
            timing.append({"t0": round(off + t0, 2), "t1": round(off + t1, 2), "text": s})
        # pausa de 0.35s entre parágrafos
        partes.append(mp3); off += dur + 0.35
        print(f"parágrafo {i+1}/{len(pars)}: {dur:.1f}s, {len(sents)} frases")
    # junta com silêncio entre parágrafos
    lista = os.path.join(tmp, "lista.txt"); sil = os.path.join(tmp, "sil.mp3")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", "0.35", "-c:a", "libmp3lame", "-b:a", "128k", sil], check=True)
    with open(lista, "w", encoding="utf-8") as f:
        for n, p in enumerate(partes):
            f.write(f"file '{p}'\n")
            if n < len(partes) - 1: f.write(f"file '{sil}'\n")
    out = os.path.join(pasta, "narracao.mp3")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lista, "-ac", "1", "-c:a", "libmp3lame", "-b:a", "192k", out], check=True)
    total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]))
    timing[-1]["t1"] = round(total, 2)
    json.dump([timing], open(os.path.join(pasta, "timing.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    json.dump(palavras, open(os.path.join(pasta, "palavras.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print(f"OK narracao.mp3 ({total:.1f}s) e timing.json ({len(timing)} frases) em {pasta}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("roteiro", nargs="?")
    ap.add_argument("--vozes", action="store_true")
    ap.add_argument("--voz")
    ap.add_argument("--modelo", default="eleven_multilingual_v2")
    ap.add_argument("--velocidade", type=float, default=1.0)
    ap.add_argument("--estabilidade", type=float, default=0.5)
    a = ap.parse_args()
    if a.vozes: listar_vozes(get_key())
    elif a.roteiro and a.voz: gerar(a.roteiro, a.voz, a.modelo, a.velocidade, a.estabilidade)
    else: ap.print_help()
