"""Escribe en comun/guia.css el bloque «estilo según la edad».

El estilo clásico (sin data-piel) cambia de aspecto según data-nivel, que pone cada guía:
  p12        1.º-2.º Primaria  «Primeros pasos»: piezas grandes y redondas, botones de juguete,
                               títulos en banderola con dibujo, resumen en nota adhesiva.
  p34 · p56  3.º-6.º Primaria  «Exploradores»: colorido pero ordenado, fichas con pestaña de color.
  e12 · e34  ESO               «Juvenil»: degradados del color de la materia, tarjeta flash oscura.
  bach       Bachillerato      «Estudio»: sobrio, poco adorno, esquinas pequeñas, foco en el texto.
Las otras pieles (min, cuaderno, poster, parciales) no se tocan.

Uso: python3 scripts/gen/estilo_edades.py   (y después subir V)"""
import os, re

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
CSS = os.path.join(RAIZ, 'comun', 'guia.css')
INI, FIN = '/* ==== estilo según la edad (scripts/gen/estilo_edades.py) ==== */', '/* ==== fin estilo según la edad ==== */'

TOK = {
    'P12': ':root[data-nivel="p12"]:not([data-piel])',
    'PM': ':root:is([data-nivel="p34"],[data-nivel="p56"]):not([data-piel])',
    'PRI': ':root:is([data-nivel="p12"],[data-nivel="p34"],[data-nivel="p56"]):not([data-piel])',
    'ESO': ':root:is([data-nivel="e12"],[data-nivel="e34"]):not([data-piel])',
    'BA': ':root[data-nivel="bach"]:not([data-piel])',
}

FUENTE = r'''
/* ---------- comunes de Primaria (1.º-6.º) ---------- */
@PRI .ft,@PRI .sh .kick,@PRI p.obj>b:first-child,@PRI .box>b:first-child,@PRI .box>.bt,@PRI .prob .et,@PRI .toc .grp{
  font-family:var(--body);text-transform:none;letter-spacing:.01em;font-size:16px}
@PRI h1{font-weight:800}
@PRI h2{border-left:0;padding-left:0;display:flex;align-items:center;gap:.45em}
@PRI h2::before{flex:none;font-size:.95em;line-height:1}
@PRI h2#cero::before{content:"🌱"} @PRI h2#img::before{content:"🖼️"} @PRI h2#reel::before{content:"🎬"}
@PRI h2#sim::before{content:"🎮"} @PRI h2#ej::before{content:"✏️"} @PRI h2#test::before{content:"⭐"}
@PRI h2#trucos::before{content:"💡"} @PRI h2#videos::before{content:"📺"} @PRI h2#mas::before{content:"🚀"}
@PRI h2#progreso::before{content:"📈"}
@PRI .secnav a:nth-child(6n+1){background:color-mix(in srgb,var(--c1) 13%,var(--surface))}
@PRI .secnav a:nth-child(6n+2){background:color-mix(in srgb,var(--c2) 13%,var(--surface))}
@PRI .secnav a:nth-child(6n+3){background:color-mix(in srgb,var(--c3) 13%,var(--surface))}
@PRI .secnav a:nth-child(6n+4){background:color-mix(in srgb,var(--c4) 13%,var(--surface))}
@PRI .secnav a:nth-child(6n+5){background:color-mix(in srgb,var(--c5) 13%,var(--surface))}
@PRI .secnav a:nth-child(6n){background:color-mix(in srgb,var(--c6) 13%,var(--surface))}
@PRI .secnav a:hover{filter:brightness(.95)}
@PRI .min1 ul{list-style:none;padding-left:0}
@PRI .min1 li{position:relative;padding-left:1.5em}
@PRI .min1 li::before{content:"★";position:absolute;left:0;color:var(--tc)}
@PRI .qz-o{border-width:2px;font-weight:600;transition:transform .12s}
@PRI .qz-o:hover{transform:translateY(-2px)}
@PRI .qz-o.ok::before{content:"✅ "} @PRI .qz-o.ko::before{content:"❌ "}
@PRI .toc a{border-left:0;border-radius:14px;padding-left:12px}
@PRI .toc a.cur{background:var(--tc);color:var(--on-accent)}
@PRI .card{border-width:2px;border-top:8px solid var(--tc);transition:transform .15s}
@PRI .card:hover{transform:translateY(-3px)}
@PRI .card:nth-child(6n+2){border-top-color:var(--c2)} @PRI .card:nth-child(6n+3){border-top-color:var(--c3)}
@PRI .card:nth-child(6n+4){border-top-color:var(--c4)} @PRI .card:nth-child(6n+5){border-top-color:var(--c5)}
@PRI .card:nth-child(6n){border-top-color:var(--c6)}
@PRI .btn,@PRI .sim button{border-width:2px;box-shadow:0 3px 0 var(--line);min-height:46px}
@PRI .btn:active,@PRI .sim button:active{transform:translateY(2px);box-shadow:none}
@PRI .sim .out{border-radius:16px}

/* ---------- 1.º-2.º Primaria: «Primeros pasos» ---------- */
@P12 #ae-fondo{opacity:.12;-webkit-mask-size:230px 230px,100% 100%;mask-size:230px 230px,100% 100%}
@P12 .sh>.ae-art{opacity:.7}
@P12 h2{display:flex;width:fit-content;max-width:100%;padding:.32em .9em .32em .6em;border-radius:22px;
  background:var(--tc);color:var(--on-accent);box-shadow:0 5px 0 color-mix(in srgb,var(--tc) 60%,#000)}
@P12 h2::before{display:grid;place-items:center;width:1.6em;height:1.6em;border-radius:50%;background:var(--surface)}
@P12 .sh .badge{width:86px;height:86px;border-radius:50%;font-size:40px;transform:rotate(-6deg);
  box-shadow:0 6px 0 color-mix(in srgb,var(--tc) 60%,#000)}
@P12 .sh .kick{font-size:17px;font-weight:700}
@P12 p.obj{border:3px solid var(--tc);border-radius:28px;background:color-mix(in srgb,var(--tc) 7%,var(--surface));
  box-shadow:0 6px 0 color-mix(in srgb,var(--tc) 30%,transparent)}
@P12 p.obj>b:first-child::before{content:"🎯 "}
@P12 .min1{border:0;border-radius:6px 6px 30px 6px;background:color-mix(in srgb,#ffd84d 32%,var(--surface));
  box-shadow:0 10px 22px rgba(0,0,0,.10);transform:rotate(-.6deg);padding:20px 26px}
@P12 .min1 .ft::before{content:"📌 "}
@P12 .min1 li::before{content:"⭐";font-size:.8em;top:.25em}
@P12 .box{border:3px solid color-mix(in srgb,var(--tc) 45%,var(--line));border-radius:26px}
@P12 .box.key{border-color:var(--c6)} @P12 .box.trap{border-color:var(--warn)}
@P12 .box.key>b:first-child::before{content:"🔑 "} @P12 .box.trap>b:first-child::before{content:"⚠️ "}
@P12 figure.fig,@P12 .sim,@P12 .prob,@P12 .qz,@P12 details.fold,@P12 .mapa,@P12 .vcard,@P12 .secnav,@P12 .eqd,@P12 .mas{border-radius:28px}
@P12 figure.fig,@P12 .prob,@P12 .qz{border-width:3px}
@P12 .sim{border-width:3px;border-style:dashed}
@P12 .secnav{border:0;background:transparent;padding:0;gap:10px}
@P12 .secnav a{font-size:16px;padding:12px 16px;border-radius:18px;box-shadow:0 3px 0 var(--line)}
@P12 .qz-o{border-radius:20px;padding:14px 18px;box-shadow:0 4px 0 var(--line);font-size:1.02em}
@P12 .qz .qq::before{display:inline-grid;place-items:center;width:1.7em;height:1.7em;margin-right:.4em;border-radius:50%;
  background:var(--tc);color:var(--on-accent);content:counter(q)}
@P12 .btn,@P12 .sim button{font-size:18px;padding:13px 20px;border-radius:20px;min-height:52px}
@P12 .sim input[type=range]{height:30px}
@P12 .card{border-radius:26px;border-width:3px;border-top-width:10px}
@P12 .card:hover{transform:translateY(-4px) rotate(-.6deg)}
@P12 .card .cn{width:fit-content;padding:7px 12px;border-radius:999px;background:var(--tc);color:var(--on-accent);font-family:var(--display);font-size:14px}
@P12 .pager a{border:3px solid var(--line);border-radius:24px;box-shadow:0 4px 0 var(--line)}
@P12 .hecho-b{border-width:3px;border-style:dashed;border-radius:28px}
@P12 .hecho-b::before{content:"🏆";font-size:2em;line-height:1}
@P12 .zero .lede::first-letter{color:var(--c5)}

/* ---------- 3.º-6.º Primaria: «Exploradores» ---------- */
@PM #ae-fondo{opacity:.09}
@PM h2{padding-bottom:.3em;border-bottom:4px solid color-mix(in srgb,var(--tc) 28%,transparent)}
@PM h2::before{display:grid;place-items:center;width:1.75em;height:1.75em;border-radius:14px;font-size:.85em;
  background:color-mix(in srgb,var(--tc) 15%,var(--surface))}
@PM .sh .badge{width:72px;height:72px;border-radius:24px;font-size:32px;transform:rotate(-3deg);
  box-shadow:0 5px 0 color-mix(in srgb,var(--tc) 60%,#000)}
@PM p.obj{border-radius:22px;border-width:2px;background:color-mix(in srgb,var(--tc) 5%,var(--surface))}
@PM p.obj>b:first-child::before{content:"🎯 "}
@PM .min1{border:2px solid color-mix(in srgb,var(--tc) 40%,var(--line));border-top:12px solid var(--tc);border-radius:22px;
  background:var(--surface);box-shadow:var(--shadow)}
@PM .box{border:2px solid color-mix(in srgb,var(--tc) 30%,var(--line));border-left-width:8px;border-radius:20px}
@PM .box.key{border-color:color-mix(in srgb,var(--c6) 40%,var(--line));border-left-color:var(--c6)}
@PM .box.trap{border-color:color-mix(in srgb,var(--warn) 40%,var(--line));border-left-color:var(--warn)}
@PM figure.fig,@PM .sim,@PM .prob,@PM .qz,@PM details.fold,@PM .mapa,@PM .vcard,@PM .secnav,@PM .mas{border-radius:22px}
@PM figure.fig,@PM .prob,@PM .qz{border-width:2px}
@PM .secnav a{border-radius:14px}
@PM .qz-o{border-radius:16px;box-shadow:0 3px 0 var(--line)}
@PM .btn,@PM .sim button{border-radius:16px}
@PM .card{border-radius:20px}
@PM .pager a{border-width:2px;border-radius:20px;box-shadow:0 3px 0 var(--line)}

/* ---------- ESO: «Juvenil» ---------- */
@ESO{--mc2:color-mix(in srgb,var(--mc) 55%,#ff3d8b)}
@supports (color:oklch(from red l c h)){@ESO{--mc2:oklch(from var(--mc) l c calc(h + 55))}}
@ESO h1{font-weight:800;letter-spacing:-.015em}
@ESO h2{border-left:0;padding-left:0;font-weight:800;letter-spacing:-.01em}
@ESO h2::before{content:"";display:block;width:64px;height:7px;border-radius:7px;margin:0 0 .5em;
  background:linear-gradient(90deg,var(--tc),var(--mc2))}
@ESO .sh .badge{border-radius:22px;transform:rotate(-5deg);background:linear-gradient(135deg,var(--mc),var(--mc2));color:#fff;
  box-shadow:0 10px 24px color-mix(in srgb,var(--mc) 35%,transparent)}
@ESO p.obj{border:2px solid transparent;border-radius:20px;
  background:linear-gradient(var(--surface),var(--surface)) padding-box,linear-gradient(120deg,var(--tc),var(--mc2)) border-box}
@ESO .min1{border:0;border-radius:22px;color:#fff;
  background:linear-gradient(135deg,color-mix(in srgb,var(--mc) 78%,#0b0f1a),color-mix(in srgb,var(--mc2) 62%,#0b0f1a));
  box-shadow:0 14px 32px color-mix(in srgb,var(--mc) 28%,transparent)}
@ESO .min1 .ft{color:rgba(255,255,255,.85)}
@ESO .min1 a{color:#fff}
@ESO .min1 mjx-container:not([display="true"]),@ESO .min1 .uni{background:rgba(255,255,255,.16)}
@ESO .box{border-radius:0 18px 18px 0}
@ESO figure.fig,@ESO .sim,@ESO .prob,@ESO .qz,@ESO details.fold,@ESO .mapa,@ESO .vcard,@ESO .mas{border-radius:20px}
@ESO .secnav{background:transparent;border:0;padding:0}
@ESO .secnav a{border:1px solid var(--line);background:var(--surface);transition:background .15s,color .15s}
@ESO .secnav a:hover{background:linear-gradient(120deg,var(--mc),var(--mc2));color:#fff;border-color:transparent}
@ESO .qz-o{border-radius:14px;transition:transform .12s,border-color .12s}
@ESO .qz-o:hover{transform:translateX(4px)}
@ESO .toc a.cur{border-left-color:var(--mc2);background:linear-gradient(90deg,color-mix(in srgb,var(--tc) 16%,transparent),transparent)}
@ESO .card{border-radius:20px;overflow:hidden;transition:transform .15s,box-shadow .15s}
@ESO .card::before{content:"";position:absolute;inset:0 0 auto 0;height:5px;background:linear-gradient(90deg,var(--mc),var(--mc2))}
@ESO .card:hover{transform:translateY(-3px);box-shadow:0 14px 30px color-mix(in srgb,var(--mc) 22%,transparent)}
@ESO .btn.pri,@ESO .sim button.pri{background:linear-gradient(120deg,var(--mc),var(--mc2));border-color:transparent;color:#fff}
@ESO .pager a{border-radius:18px}
@ESO .pager a:hover{border-color:var(--mc2)}

/* ---------- Bachillerato: «Estudio» ---------- */
@BA{--medida:68ch}
@BA body{line-height:1.9}
@BA #ae-fondo{opacity:.035}
@BA .sh>.ae-art{opacity:.22}
@BA h1{letter-spacing:-.01em}
@BA h2{border-left:0;padding:0 0 .35em;border-bottom:2px solid var(--line)}
@BA .sh .badge{background:transparent;color:var(--tc);border:2px solid var(--tc);border-radius:10px;box-shadow:none;width:56px;height:56px;font-size:24px}
@BA p.obj{border:1px solid var(--line);border-left:4px solid var(--tc);border-radius:10px;background:var(--surface)}
@BA .min1{border:1px solid var(--line);border-left:4px solid var(--tc);border-radius:10px;background:var(--surface)}
@BA .box{border-radius:0 10px 10px 0;border-left-width:4px}
@BA figure.fig,@BA .sim,@BA .prob,@BA .qz,@BA details.fold,@BA .mapa,@BA .vcard,@BA .mas,@BA .eqd{border-radius:10px}
@BA .sim{border-width:1px}
@BA .secnav{background:transparent;border:0;border-bottom:1px solid var(--line);border-radius:0;padding:0 0 12px;gap:2px 6px}
@BA .secnav a{background:transparent;border-radius:6px;padding:7px 9px;color:var(--muted)}
@BA .secnav a:hover{background:transparent;color:var(--tc);text-decoration:underline}
@BA .qz-o{border-radius:8px}
@BA .card{border-radius:10px;box-shadow:none}
@BA .card:hover{box-shadow:var(--shadow)}
@BA .pager a{border-radius:10px}
@BA .tag,@BA .pill{border-radius:6px}
@BA .btn,@BA .sim button{border-radius:8px}
@BA .mas{background:var(--surface)}

@media (max-width:600px){
  @P12 .sh .badge{width:62px;height:62px;font-size:28px}
  @P12 h2{font-size:1.25em}
  @PM .sh .badge{width:56px;height:56px;font-size:24px}
}
@media print{
  @PRI h2,@ESO h2,@BA h2{background:none;color:#000;box-shadow:none;border:0}
  @PRI h2::before,@ESO h2::before{display:none}
  @PRI .min1,@ESO .min1{transform:none;box-shadow:none;background:#fff;color:#000;border:1px solid #999}
}
'''


def css():
    s = FUENTE
    for k in sorted(TOK, key=len, reverse=True):
        s = re.sub('@' + k + r'(?![A-Z0-9])', TOK[k], s)
    return INI + s + FIN + '\n'


def main():
    t = open(CSS, encoding='utf-8').read()
    bloque = css()
    if INI in t:
        t = re.sub(re.escape(INI) + '.*?' + re.escape(FIN) + r'\n?', lambda m: bloque, t, flags=re.S)
    else:
        t = t.rstrip('\n') + '\n' + bloque
    open(CSS, 'w', encoding='utf-8').write(t)
    print('guia.css: bloque de estilo por edad escrito')


if __name__ == '__main__':
    main()
