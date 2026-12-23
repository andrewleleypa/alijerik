"""Pinta el formulario de campaña nueva y la pantalla de entrada con datos de mentira y captura 2 PNG por CDP.
Uso: python capturar_campana_y_entrar.py   (necesita EFICORE_REPO y DATABASE_URL; todo se escribe junto a este script)."""
import os, sys, io, json, base64, asyncio, threading, subprocess, time, urllib.request, http.server
AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get("EFICORE_REPO")
if not REPO or not os.path.isdir(REPO):
    sys.exit("Falta la variable de entorno EFICORE_REPO con la carpeta del repo de Eficore.")
sys.dont_write_bytecode = True
sys.path.insert(0, REPO)
os.environ.setdefault("PYTEST_CURRENT_TEST", "x")
if not os.environ.get("DATABASE_URL"):
    sys.exit("Falta DATABASE_URL: una dirección sin servidor real; el script solo pinta plantillas y nunca se conecta.")
from app import web, whatsapp, campanas

class Req:
    def __init__(s):
        s.session = {"csrf": "t0ken"}; s.scope = {"type": "http"}
        s.query_params = {}; s.headers = {}; s.cookies = {}

class Num:
    phone_number_id = "100000000000001"; etiqueta = "50760000001"

CUERPO = "Hola, {{1}}. Te recordamos tu cita del {{2}} en Clínica Demo. Responde a este mensaje si necesitas cambiarla."
res = whatsapp.resumen_plantilla({"components": [{"type": "BODY", "text": CUERPO}]})
tpl = [{"nombre": "recordatorio_cita", "idioma": "es", "cuerpo": res["cuerpo"],
        "header_tipo": res["header_tipo"], "variables": res["variables"]}]
base = {"request": Req(), "raiz": "", "v2_on": True, "estatico_v": web._VERSION_CSS}
env = web.plantillas.env
PAG = os.path.join(AQUI, "paginas"); os.makedirs(PAG, exist_ok=True)
def w(n, h): io.open(os.path.join(PAG, n), "w", encoding="utf-8").write(h)
w("campana.html", env.get_template("campana_nueva.html").render(
    **base, numeros=[Num()], plantillas=tpl, campos_contacto=list(campanas.CAMPOS_CONTACTO),
    usuario={"id": "u1", "nombre": "Ada Acme", "rol": "supervisor"}))
w("entrar.html", env.get_template("login.html").render(**base, paso="email"))
print("variables:", res["variables"])

STATIC = os.path.join(REPO, "app", "static")
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, p):
        p = p.split("?", 1)[0]
        if p.startswith("/static/"): return os.path.join(STATIC, p[8:].replace("/", os.sep))
        return os.path.join(PAG, p.lstrip("/"))
    def log_message(self, *a): pass
    def end_headers(self): self.send_header("Cache-Control", "no-store"); super().end_headers()
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8772), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
ch = subprocess.Popen([CHROME, "--headless=new", "--remote-debugging-port=9345",
                       "--user-data-dir=" + os.path.join(AQUI, "perfil-chrome"),
                       "--hide-scrollbars", "--no-first-run", "about:blank"])
import websockets
async def main():
    for _ in range(40):
        try:
            pag = [t for t in json.load(urllib.request.urlopen("http://127.0.0.1:9345/json")) if t["type"] == "page"][0]["webSocketDebuggerUrl"]; break
        except Exception: time.sleep(0.5)
    async with websockets.connect(pag, max_size=None) as ws:
        n = [0]
        async def cdp(m, **p):
            n[0] += 1; await ws.send(json.dumps({"id": n[0], "method": m, "params": p}))
            while True:
                r = json.loads(await ws.recv())
                if r.get("id") == n[0]:
                    if "error" in r: raise RuntimeError(r["error"])
                    return r.get("result", {})
        async def ev(js): return (await cdp("Runtime.evaluate", expression=js, returnByValue=True))["result"].get("value")
        FILL = {
          "campana": """(function(){
            var f=document.querySelector('input[name=nombre]'); f.value='Recordatorio de citas';
            var rows=document.querySelectorAll('.var-row');
            function setSel(el,v){el.value=v; el.dispatchEvent(new Event('change',{bubbles:true}));}
            setSel(rows[0].querySelector('.v-origen'),'variable'); setSel(rows[0].querySelector('.v-input'),'nombre');
            setSel(rows[1].querySelector('.v-origen'),'texto');
            var i=rows[1].querySelector('.v-input'); i.value='viernes 4 de diciembre'; i.dispatchEvent(new Event('input',{bubbles:true}));
            return 1})()""",
          "entrar": "(function(){var e=document.querySelector('input[name=email]'); e.value='ada@ejemplo.com'; document.activeElement.blur(); return 1})()"}
        for nom, pg in [("campana-nueva-claro", "campana"), ("entrar-claro", "entrar")]:
            await cdp("Emulation.setDeviceMetricsOverride", width=1440, height=900, deviceScaleFactor=2, mobile=False)
            await cdp("Page.navigate", url="http://127.0.0.1:8772/%s.html" % pg)
            await asyncio.sleep(2)
            await ev("try{localStorage.setItem('eficore-tema','light')}catch(e){}; document.documentElement.setAttribute('data-theme','light'); 1")
            await ev(FILL[pg]); await asyncio.sleep(1)
            img = await cdp("Page.captureScreenshot", format="png")
            open(os.path.join(AQUI, nom + ".png"), "wb").write(base64.b64decode(img["data"]))
            print("==", nom, (await ev("document.body.innerText.slice(0,700)")).replace("\n", " | "))
try: asyncio.run(main())
finally:
    ch.kill(); srv.shutdown()
