import mimetypes, os, sys
import requests
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))
URL = "https://api.stability.ai/v2beta/3d/stable-fast-3d"
key = (os.getenv("STABILITY_API_KEY") or "").strip()
if len(sys.argv) < 2:
    sys.exit("Pass an image path")
path = sys.argv[1]
mime = mimetypes.guess_type(path)[0] or "image/jpeg"
raw = open(path, "rb").read()
print(f"image: {path} | {mime} | {len(raw)/1024:.0f} KB")
variants = {
    "A) image only": dict(headers={"Authorization": f"Bearer {key}"}, files={"image": ("image.jpg", raw, mime)}, data={}),
    "B) image + my params": dict(headers={"Authorization": f"Bearer {key}"}, files={"image": ("image.jpg", raw, mime)}, data={"texture_resolution": "2048", "foreground_ratio": "0.85", "remesh": "none"}),
    "C) image only + Accept */*": dict(headers={"Authorization": f"Bearer {key}", "Accept": "*/*"}, files={"image": ("image.jpg", raw, mime)}, data={}),
}
for name, kw in variants.items():
    r = requests.post(URL, timeout=180, **kw)
    body = r.text[:300] if r.status_code != 200 else f"<{len(r.content)} bytes>"
    print(f"\n{name}\n  status: {r.status_code} | content-type: {r.headers.get('content-type')}\n  body: {body}")
    if r.status_code == 200:
        open("test_output.glb", "wb").write(r.content)
        print("  saved -> test_output.glb")
        break
