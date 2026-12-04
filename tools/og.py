# Draws the share image (og.jpg, 1200x630): blurred video covers, client pictures in two rows, name and role.
# Two rows keep every picture inside the centre square that Instagram and WhatsApp crop the preview to.
#   python3 tools/og.py   (needs Google Chrome; writes og.jpg)
import os, subprocess, tempfile

site = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
codes = ("DVg-_5giapC DfC3_uyAuWY DOb2Co7jLV3 Da8CmrlyVYc DXbzIv-Sq0B DW4X4aAiRFF DeBvhCLy_g9 Dc_mgAvu1sw DZdEccwMUZw "
         "DbLn3AFymYy Dd3sQYth69J DWsICUqCcpT DFYYiZxNKpO DcyrXDSJNMK DOjJJ_jjMEQ Dd6h-e1BIfA DaAnRdClRgY DVeGTOBkWaC "
         "De-2bbIv9ys Dd_95hIJXv1 DXO4886yffD DZdEP5eJXfQ DN8Rv9wDDeI DZH2QHyyU8l DZI0BsiswX9 DXWoUEQyTQs Dc4iVrPhb7p "
         "C9M5-oRxNgr DdwH1lLyoTe").split()
codes = [c for c in codes if os.path.exists(f"{site}/covers/{c}.jpg")]
avatars = [["rpn", "itsdesignertom", "justdodani", "artzenmedia", "marisa", "shootsroman", "hasnatcreates"],
           ["ossa.ai", "saturate.be", "higgsfield.ai", "invideo.io", "feedbackloop0", "philsitter", "warmblu.studio"]]

offs = [-60, -150, -20, -110, -40, -170, -80, -10, -130]
cols, k = "", 0
for i in range(9):
    t = ""
    for _ in range(3):
        t += f'<div class="t"><img src="file://{site}/covers/{codes[k % len(codes)]}.jpg"></div>'; k += 1
    cols += f'<div class="col" style="left:{6 + i * 134}px;top:{offs[i]}px">{t}</div>'
rows = "".join('<div class="row">' + "".join(f'<img class="av" src="file://{site}/avatars/{a}.jpg">' for a in r) + "</div>"
               for r in avatars)

html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: Inter; src: url(file://{site}/fonts/inter-latin.woff2) format('woff2'); font-weight: 100 900; }}
* {{ margin: 0; box-sizing: border-box; }}
body {{ width: 1200px; height: 630px; overflow: hidden; background: #fff; font-family: Inter, sans-serif; letter-spacing: -0.02em; position: relative; }}
.bg {{ position: absolute; inset: 0; }}
.col {{ position: absolute; width: 120px; display: grid; gap: 14px; }}
.t {{ width: 120px; height: 213px; border-radius: 6px; overflow: hidden; background: #f5f5f4; }}
.t img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
.blur {{ position: absolute; inset: 0; backdrop-filter: blur(16px);
  -webkit-mask-image: radial-gradient(ellipse 640px 330px at 50% 50%, #000 40%, transparent 100%); }}
.wash {{ position: absolute; inset: 0; background: radial-gradient(ellipse 600px 310px at 50% 50%,
  rgba(255,255,255,0.96) 0%, rgba(255,255,255,0.88) 45%, rgba(255,255,255,0.7) 80%, rgba(255,255,255,0.62) 100%); }}
.c {{ position: absolute; inset: 0; display: grid; place-content: center; justify-items: center; text-align: center; color: #111; }}
.avs {{ display: grid; gap: 10px; justify-items: center; margin-bottom: 30px; }}
.row {{ display: flex; }}
.av {{ width: 70px; height: 70px; border-radius: 50%; border: 3px solid #fff; object-fit: cover; box-shadow: 0 6px 16px rgba(0,0,0,0.14); }}
.av + .av {{ margin-left: -12px; }}
.name {{ font-weight: 500; font-size: 60px; line-height: 1; }}
.role {{ font-size: 24px; color: #8f8f8f; margin-top: 14px; letter-spacing: -0.01em; }}
</style></head><body>
<div class="bg">{cols}</div><div class="blur"></div><div class="wash"></div>
<div class="c"><div class="avs">{rows}</div><p class="name">HASIBULLAH</p><p class="role">Video editor and motion designer</p></div>
</body></html>"""

tmp = tempfile.mkdtemp()
open(f"{tmp}/og.html", "w").write(html)
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars",
                "--force-device-scale-factor=1", "--window-size=1200,630", "--virtual-time-budget=3000",
                f"--screenshot={tmp}/og.png", f"file://{tmp}/og.html"], capture_output=True)
subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "86", f"{tmp}/og.png", "--out", f"{site}/og.jpg"], capture_output=True)
print("wrote", f"{site}/og.jpg")
