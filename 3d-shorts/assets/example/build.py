"""Imagine You Wake Up 9 Feet Tall: HyperFrames build (Three.js PBR scenes + emotion graphics + Epidemic audio).
python build.py [RW RH]   (needs video/assets/transcript.json + voiceover.wav)
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
VID = os.path.join(HERE, "video"); COMP = os.path.join(VID, "compositions"); os.makedirs(COMP, exist_ok=True)
W, H = 1080, 1920
RW, RH = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (810, 1440)

def norm(s): return re.sub(r"[^a-z0-9]", "", s.lower().replace("’", "'"))
d = json.load(open(os.path.join(VID, "assets", "transcript.json"), encoding="utf-8"))
WORDS = [dict(text=w["text"], start=float(w["start"]), end=float(w["end"])) for w in (d["words"] if isinstance(d, dict) else d) if norm(w["text"])]
for w in WORDS:  # ASR slip: "then you're still growing" -> "and"
    if norm(w["text"]) == "then" and 45.0 < w["start"] < 45.4: w["text"] = "and"
NW = [norm(w["text"]) for w in WORDS]
def find(ph, after=0):
    toks = [norm(x) for x in ph.split() if norm(x)]
    for i in range(after, len(NW)):
        if all(i + k < len(NW) and NW[i + k] == toks[k] for k in range(len(toks))): return i
    raise SystemExit("not found: " + ph)
def at(ph, after=0): return round(WORDS[find(ph, after)]["start"], 3)
END = round(WORDS[-1]["end"] + 3.4, 3)
iBut = find("but that night")
E = dict(
  yesterday=at("yesterday"), today=at("today"), nine=at("nine feet"), stand=at("you stand"), bang=at("bang"), head=at("your head"),
  clothes=at("your clothes"), phone=at("your phone"), squeeze=at("you squeeze"), mom=at("your mom"), then=at("then she"), picture=at("picture"),
  lunch=at("by lunch"), twenty=at("20 million"), nba=at("nba"), brands=at("brands want"), strangers=at("strangers line"),
  guinness=at("then guinness"), world=at("world record"), girl=at("every girl"), dms=at("your dms"), dunk=at("you dunk"),
  fight=at("and nobody"), fightYou=at("fight you"), again=at("again"), andNo=at("and no"), every=at("every part"), yes=at("yes"), too=at("too"),
  but=at("but that night"), heart=at("your heart"), pushing=at("pushing"), almost=at("almost"), knees=at("your knees"), ache=at("ache"),
  step=at("step", iBut), bones=at("bones"), weight=at("weight"), search=at("you search"), robert=at("robert"), eight=at("eight feet"),
  died=at("died"), thenM=at("measure") - 0.2, still=at("still growing"), so=at("so would"), keep=at("keep the"), pill=at("pill"), end=END)

SHOTS = [("feet", 0), ("bro", E["yesterday"] - .1), ("tall", E["today"] - .1), ("stand", E["stand"] - .12), ("ceiling", E["head"] - .05),
         ("rip", E["clothes"] - .1), ("phone", E["phone"] - .1), ("door", E["squeeze"] - .15), ("mom", E["mom"] - .05), ("photo", E["then"] - .05),
         ("viral", E["lunch"] - .1), ("scouts", E["nba"] - .1), ("line", E["strangers"] - .1), ("record", E["guinness"] - .15),
         ("girls", E["girl"] - .15), ("dunk", E["dunk"] - .25), ("fight", E["fight"] - .05), ("smirk", E["andNo"] - .05),
         ("night", E["but"] - .1), ("heart", E["heart"] - .2), ("knees", E["knees"] - .05), ("search", E["search"] - .15),
         ("wadlow", E["robert"] - .1), ("measure", E["thenM"] - .05), ("final", E["so"] - .1)]
shots = [dict(name=n, start=round(max(0, s), 3)) for n, s in SHOTS]
for k, s in enumerate(shots): s["end"] = shots[k+1]["start"] if k + 1 < len(shots) else END

# ---------------- captions
groups, cur = [], []
for k, w in enumerate(WORDS):
    cur.append(w); gap = WORDS[k+1]["start"] - w["end"] if k + 1 < len(WORDS) else 9
    if len(cur) >= 4 or re.search(r"[.?!,]$", w["text"]) or gap > 0.22: groups.append(cur); cur = []
if cur: groups.append(cur)
groups = [g for g in groups if g[0]["start"] < E["so"] - 0.2]
cap_html, cap_js = [], []
for gi, g in enumerate(groups):
    st = max(0.1, g[0]["start"] - 0.04); en = g[-1]["end"] + 0.2
    if gi + 1 < len(groups): en = min(en, groups[gi+1][0]["start"] - 0.02)
    txt = " ".join(w["text"] for w in g)
    cap_html.append(f'<div id="cap{gi}" class="cap" style="opacity:0">{txt}</div>')
    cap_js.append(f'tl.fromTo("#cap{gi}",{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.12,ease:"back.out(2)"}},{st:.3f});'
                  f'tl.to("#cap{gi}",{{opacity:0,duration:.1}},{max(st+0.15,en-0.1):.3f});tl.set("#cap{gi}",{{visibility:"hidden"}},{en:.3f});')
open(os.path.join(COMP, "captions.html"), "w", encoding="utf-8").write(f'''<template>
<style>
#root {{ position:absolute; inset:0; }}
.cap {{ position:absolute; left:0; width:{W}px; top:1290px; padding:0 90px; box-sizing:border-box; text-align:center;
  font-family:'Inter'; font-weight:900; font-size:64px; line-height:1.12; color:#fff; letter-spacing:-0.4px;
  -webkit-text-stroke:10px rgba(8,8,12,.92); paint-order:stroke fill; text-shadow:0 6px 24px rgba(0,0,0,.55); }}
</style>
<div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{chr(10).join(cap_html)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cap_js)}
window.__timelines["captions"] = tl;
</script>
</template>
''')

# ---------------- audio (Epidemic Sound only)
A = os.path.join(VID, "assets")
def dur(f): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip() or 0)
aud = []; n = [0]
def tr(name, start, d, vol, ms=0, fin=0, fout=0, lane=None):
    p = os.path.join(A, name) if name.startswith("voice") else os.path.join(A, "sfx", name)
    if not os.path.exists(p) or dur(p) <= 0: print("missing", name); return
    start = max(0, start); d = min(d, END - start, dur(p) - ms)
    if d <= 0.05: return
    src = ("assets/" if name.startswith("voice") else "assets/sfx/") + name
    x = (f' data-media-start="{ms:.2f}"' if ms else "") + (f' data-fade-in="{fin}"' if fin else "") + (f' data-fade-out="{fout}"' if fout else "")
    n[0] += 1
    aud.append(f'<audio id="a{n[0]}" class="clip" src="{src}" data-start="{start:.3f}" data-duration="{d:.3f}" data-track-index="{lane or 10 + n[0] % 14}" data-volume="{vol}"{x}></audio>')
tr("voiceover.wav", 0, END, 1.0, lane=9)
# beds
tr("birds.mp3", 0, E["lunch"] + .3, .16, ms=8, fin=.8, fout=.5)
tr("night.mp3", E["but"] - .1, E["thenM"] - E["but"] + .3, .32, ms=5, fin=.4, fout=.4)
tr("night.mp3", E["thenM"] - .1, END - E["thenM"] + .1, .3, ms=40, fin=.3, fout=1.5)
# music: fun hip-hop from TODAY to the night cut, dark drone after
tr("music_fun.mp3", E["today"] - .1, E["but"] - E["today"] + .05, .27, ms=0, fin=.9, fout=.12)
tr("music_dark.mp3", E["but"] - .05, END - E["but"] + .05, .42, ms=2, fin=.9, fout=2)
# morning
tr("bed.mp3", .35, 1.6, .5)
tr("whoosh.mp3", E["yesterday"] - .3, 1.6, .25)
tr("whoosh2.mp3", E["today"] - .35, 2.2, .3)
tr("bed.mp3", E["stand"], 1.6, .7)
tr("foot.mp3", E["stand"] + .3, 1.2, .55)
tr("thud.mp3", E["bang"], .8, 1.0)
tr("ceiling.mp3", E["bang"] + .02, .8, .7)
tr("boom.mp3", E["bang"], 2.4, .45, fout=.8)
tr("debris.mp3", E["bang"] + .2, 2.6, .5, fout=.6)
tr("rip.mp3", E["clothes"] + .28, .5, 1.0)
tr("rip2.mp3", E["clothes"] + .36, 1.1, .6, fout=.3)
tr("ping.mp3", E["phone"] + .25, 1.0, .3)
tr("door.mp3", E["squeeze"] + .1, 1.5, .6, ms=1.0, fout=.3)
tr("foot.mp3", E["squeeze"] + .35, 1.2, .5); tr("foot.mp3", E["squeeze"] + .95, 1.2, .45)
tr("scream.mp3", E["mom"] + .12, .85, .75)
tr("shutter.mp3", E["picture"] + .05, .65, .85)
# city
tr("whoosh2.mp3", E["lunch"] - .35, 2.2, .3)
tr("shutters.mp3", E["lunch"] + .2, 2.2, .45)
for i, dt in enumerate([.3, .55, .75, .9, 1.05]): tr("ping.mp3", E["twenty"] + dt, 1.0, .22 + i * .03)
tr("vibrate.mp3", E["nba"] + .05, 2.0, .55, fout=.3)
tr("ping.mp3", E["brands"] + .05, 1.0, .35)
tr("shutters.mp3", E["strangers"] + .1, 2.2, .5); tr("shutter.mp3", E["strangers"] + 1.1, .65, .5)
tr("whoosh.mp3", E["guinness"] - .3, 1.6, .3)
tr("fanfare.mp3", E["world"] - .05, 4.4, .55, fout=.8)
tr("confetti.mp3", E["world"], 3.0, .55, fout=.8)
tr("cheer.mp3", E["world"] + .15, 3.4, .5, fout=.8)
tr("wow.mp3", E["girl"] + .05, 2.2, .45, fout=.4)
tr("ooh.mp3", E["girl"] + .2, 2.0, .25, fout=.4)
for i, dt in enumerate([0, .18, .36, .52, .66]): tr("ping.mp3", E["dms"] + dt, .9, .25 + i * .02)
tr("whoosh2.mp3", E["dunk"] - .5, 2.0, .28)
tr("dunk.mp3", E["dunk"] + .6 - .24, 2.6, .75, fout=.6)
tr("foot.mp3", E["fight"] + .05, 1.2, .45)
tr("gulp.mp3", E["fightYou"] + .15, .4, .9)
tr("ooh.mp3", E["too"] + .05, 2.6, .55, fout=.5)
# night
tr("boom.mp3", E["but"] - .05, 4.0, .55, fout=1.2)
tr("heart.mp3", E["heart"] - .15, 2.9, .75); tr("heart.mp3", E["heart"] + 2.72, min(2.9, E["knees"] - E["heart"] - 2.6), .75, fout=.3)
tr("knee.mp3", E["knees"] + .35, .4, 1.0); tr("knee.mp3", E["ache"] + .15, .4, .9); tr("foot.mp3", E["step"] + .05, 1.2, .5); tr("knee.mp3", E["bones"] + .25, .4, .85)
tr("whoosh.mp3", E["search"] - .3, 1.6, .25)
tr("typing.mp3", E["search"] + .15, 1.15, .45, fout=.15)
tr("sting.mp3", E["died"] - .02, 4.5, .65, fout=1.0)
tr("tape.mp3", E["thenM"] + .3, .65, .8)
tr("riser.mp3", E["still"] - 3.6, 3.6, .5, ms=6.1)
tr("boom.mp3", E["still"], 3.5, .7, fout=1.0)
tr("whoosh2.mp3", E["so"] - .3, 2.2, .25)
tr("heart.mp3", E["so"] + .5, 2.9, .35, fout=.8)

# ---------------- page
DATA = json.dumps(dict(shots=shots, E=E, end=END))
html = open(os.path.join(HERE, "scene_template.html"), encoding="utf-8").read()
html = html.replace("__END__", f"{END:.3f}").replace("__DATA__", DATA).replace("__AUDIO__", "\n".join(aud)).replace("__RW__", str(RW)).replace("__RH__", str(RH))
open(os.path.join(VID, "index.html"), "w", encoding="utf-8").write(html)
print(f"built {END:.1f}s, {len(groups)} caption groups, {len(aud)} audio clips, 3D {RW}x{RH}")
for s in shots: print(f"  {s['name']:8s} {s['start']:6.2f} -> {s['end']:6.2f}")
