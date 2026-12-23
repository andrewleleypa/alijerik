"""Pinta inbox_v2 con lista e hilo de mentira y captura 4 PNG por CDP.
Uso: python capturar_bandeja.py   (necesita EFICORE_REPO y DATABASE_URL; todo se escribe junto a este script y el repo solo se LEE)."""
import os, sys, io, json, base64, asyncio, threading, subprocess, time, urllib.request, functools, http.server
AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get("EFICORE_REPO")
if not REPO or not os.path.isdir(REPO):
    sys.exit("Falta la variable de entorno EFICORE_REPO con la carpeta del repo de Eficore.")
sys.dont_write_bytecode = True
sys.path.insert(0, REPO)
os.environ.setdefault("PYTEST_CURRENT_TEST", "x")
if not os.environ.get("DATABASE_URL"):
    sys.exit("Falta DATABASE_URL: una dirección sin servidor real; el script solo pinta plantillas y nunca se conecta.")
from app import web

CID = "c0000000-0000-0000-0000-000000000001"
def fila(i, nombre, canal, prev, edad, asig, tel):
    return {"id": CID if i == 1 else "c0000000-0000-0000-0000-00000000000%d" % i,
            "nombre": nombre, "telefono": tel, "canal": canal, "multi_canal": False,
            "preview": prev, "edad": edad, "hora": "hoy", "asignada_nombre": asig,
            "numero": None, "ultimo_entrante": 0, "vence_pronto": False, "mencion": False}
LISTA = [
    fila(1, "Carla Ríos", "whatsapp", "Gracias. ¿Puedo pagar con tarjeta?", "2 min", "Ada Acme", "50760000001"),
    fila(2, "Luis Batista", "whatsapp", "¿A qué hora abren el sábado?", "8 min", None, "50760000002"),
    fila(3, "Marta Him", "instagram", "Vi su promoción, ¿sigue vigente?", "21 min", "Ada Acme", "50760000003"),
    fila(4, "Óscar Pinzón", "whatsapp", "Listo, ya hice la transferencia.", "1 h", "Dana Demo", "50760000004"),
    fila(5, "Elena Cedeño", "messenger", "Necesito reprogramar, por favor.", "ayer", "Ada Acme", "50760000005"),
]
def msg(i, d, autor, hora, txt, interno=False):
    return {"id": "m-%d" % i, "autor_tipo": "agente" if d == "saliente" else "cliente",
            "interno": interno, "direccion": d, "tipo": "texto", "autor": autor, "hora": hora,
            "contenido": txt, "estado": "leído" if d == "saliente" and not interno else ""}
MSGS = [
    msg(1, "entrante", "Carla Ríos", "9:12", "Buenos días, quisiera cambiar mi cita del jueves."),
    msg(2, "saliente", "Ada Acme", "9:13", "Hola, Carla. Con gusto. ¿Te sirve el viernes a las 10:00 a. m.?"),
    msg(3, "entrante", "Carla Ríos", "9:15", "Sí, perfecto. ¿En la sucursal de Costa del Este?"),
    msg(4, "saliente", "Ada Acme", "9:16", "@Dana confirma que el viernes hay cupo en Costa del Este.", interno=True),
    msg(5, "saliente", "Ada Acme", "9:18", "Esa misma. Quedas agendada para el viernes a las 10:00 a. m."),
    msg(6, "entrante", "Carla Ríos", "9:19", "Gracias. ¿Puedo pagar con tarjeta?"),
]
CONV = {
    "id": CID, "nombre": "Carla Ríos", "telefono": "50760000001", "canal": "whatsapp",
    "canal_etiqueta": "WhatsApp", "estado": "abierta", "ventana_abierta": True,
    "asignada_a": "u1", "asignada_nombre": "Ada Acme", "numero": None, "multi_numero": False,
    "multi_canal": False, "abierta_otra": None, "abierta_otra_canal": None, "contacto_id": None,
    "nombre_real": "Carla Ríos", "cedula": "8-000-000", "telefono_editable": False,
    "email": "carla@ejemplo.com", "notas": "", "cedula_dup": None, "uniones": [],
    "historial_total": 1, "historial": [{"id": CID, "estado": "abierta", "fecha": "hoy 9:12",
                                         "canal": "whatsapp", "numero": None}],
}
class Req:
    def __init__(s):
        s.session = {"csrf": "t0ken"}; s.scope = {"type": "http"}
        s.query_params = {}; s.headers = {}; s.cookies = {}
def pintar(conv):
    ctx = {"request": Req(), "usuario": {"id": "u1", "nombre": "Ada Acme", "rol": "supervisor"},
           "conv": conv, "conversaciones": LISTA, "mensajes": MSGS if conv else [],
           "agentes": [{"id": "u1", "nombre": "Ada Acme"}, {"id": "u2", "nombre": "Dana Demo"}],
           "conteos": {"u1": 3, "u2": 1}, "queue_count": 1, "estado_activo": "abierta",
           "alcance_activo": "todas", "q": "", "raiz": "", "activa_id": CID if conv else "",
           "plantillas_on": True, "adjuntos_on": True, "overflow": False, "vistas": {},
           "etiqueta_canal": lambda c: {"whatsapp": "WhatsApp", "instagram": "Instagram", "messenger": "Messenger"}.get(c, c),
           "tema": "light", "sin_leer": 0, "flash": None, "tono": None, "horas_ventana": 20,
           "menciones_count": 0, "tenant_nombre": "Clínica Demo"}
    return web.plantillas.env.get_template("inbox_v2.html").render(**ctx)

PAG = os.path.join(AQUI, "paginas"); os.makedirs(PAG, exist_ok=True)
io.open(os.path.join(PAG, "hilo.html"), "w", encoding="utf-8").write(pintar(CONV))
io.open(os.path.join(PAG, "lista.html"), "w", encoding="utf-8").write(pintar(None))

STATIC = os.path.join(REPO, "app", "static")
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, p):
        p = p.split("?", 1)[0]
        if p.startswith("/static/"): return os.path.join(STATIC, p[8:].replace("/", os.sep))
        return os.path.join(PAG, p.lstrip("/"))
    def log_message(self, *a): pass
    def end_headers(self): self.send_header("Cache-Control", "no-store"); super().end_headers()
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8771), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
perfil = os.path.join(AQUI, "perfil-chrome")
ch = subprocess.Popen([CHROME, "--headless=new", "--remote-debugging-port=9344", "--user-data-dir=" + perfil,
                       "--hide-scrollbars", "--no-first-run", "about:blank"])
import websockets
async def main():
    for _ in range(40):
        try:
            pag = [t for t in json.load(urllib.request.urlopen("http://127.0.0.1:9344/json")) if t["type"] == "page"][0]["webSocketDebuggerUrl"]; break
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
        casos = [("bandeja-escritorio-claro", "hilo", 1440, 900, 1, False, "light"),
                 ("bandeja-escritorio-oscuro", "hilo", 1440, 900, 1, False, "dark"),
                 ("bandeja-telefono-hilo", "hilo", 390, 844, 3, True, "light"),
                 ("bandeja-telefono-lista", "lista", 390, 844, 3, True, "light")]
        for nom, pg, w, h, sc, mob, th in casos:
            await cdp("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=sc, mobile=mob)
            await cdp("Page.navigate", url="http://127.0.0.1:8771/%s.html" % pg)
            await asyncio.sleep(2)
            await ev("try{localStorage.setItem('eficore-tema','%s')}catch(e){}; document.documentElement.setAttribute('data-theme','%s');"
                     "var a=document.getElementById('notif-aviso'); if(a) a.remove(); 1" % (th, th))
            await asyncio.sleep(1)
            img = await cdp("Page.captureScreenshot", format="png")
            open(os.path.join(AQUI, nom + ".png"), "wb").write(base64.b64decode(img["data"]))
            print("==", nom, (await ev("document.body.innerText.slice(0,600)")).replace("\n", " | "))
try: asyncio.run(main())
finally:
    ch.kill(); srv.shutdown()
