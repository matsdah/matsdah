"""Genera las imágenes del perfil: banner, títulos, tarjetas y líneas divisoras.

Uso, desde cualquier carpeta:  python3 assets/generar.py
Para cambiar una tarjeta, editá TARJETAS (al final) y volvé a correrlo.
Si cambiás un texto, actualizá también el alt de esa imagen en README.md.
"""
import os
OUT=os.path.dirname(os.path.abspath(__file__)); NAME='Mateo Andrioli'
A={ # tipografía arcade 7x7 de trazo doble
'M':'1100011 1110111 1111111 1111111 1101011 1100011 1100011','A':'0011100 0110110 1100011 1100011 1111111 1100011 1100011',
'T':'1111110 0011000 0011000 0011000 0011000 0011000 0011000','E':'1111111 1100000 1100000 1111110 1100000 1100000 1111111',
'O':'0111110 1100011 1100011 1100011 1100011 1100011 0111110','N':'1100011 1110011 1111011 1111111 1101111 1100111 1100011',
'D':'1111100 1100110 1100011 1100011 1100011 1100110 1111100','R':'1111110 1100011 1100011 1100111 1111100 1101110 1100111',
'I':'1111110 0011000 0011000 0011000 0011000 0011000 1111110','L':'1100000 1100000 1100000 1100000 1100000 1100000 1111111',' ':'000 '*7,
'S':'0111110 1100011 1100000 0111110 0000011 1100011 0111110','Y':'1100011 1100011 0110110 0011100 0011000 0011000 0011000','U':'1100011 1100011 1100011 1100011 1100011 1100011 0111110',
'C':'0011110 0110011 1100000 1100000 1100000 0110011 0011110','K':'1100011 1100110 1101100 1111000 1111100 1101110 1100111','P':'1111110 1100011 1100011 1100011 1111110 1100000 1100000',
'H':'1100011 1100011 1100011 1111111 1100011 1100011 1100011','V':'1100011 1100011 1100011 1110111 0111110 0011100 0001000','J':'0000011 0000011 0000011 0000011 0000011 1100011 0111110',
'Ñ':'0111110 0000000 1110011 1111011 1111111 1101111 1100111'}
F={ # tipografía chica, 7 filas + descendente
'B':'11110 10001 10001 11110 10001 10001 11110','I':'111 010 010 010 010 010 111','A':'01110 10001 10001 11111 10001 10001 10001','T':'11111 00100 00100 00100 00100 00100 00100',
'a':'0000 0000 0110 0001 0111 1001 0111','á':'0010 0100 0110 0001 0111 1001 0111','c':'0000 0000 0111 1000 1000 1000 0111','k':'1000 1000 1001 1010 1100 1010 1001',
'e':'0000 0000 0110 1001 1111 1000 0111','n':'0000 0000 1110 1001 1001 1001 1001','d':'0001 0001 0111 1001 1001 1001 0111','g':'0000 0000 0111 1001 1001 0111 0001 0110',
'i':'1 0 1 1 1 1 1','í':'001 010 000 010 010 010 010','r':'000 000 101 110 100 100 100','f':'011 100 111 100 100 100 100','o':'0000 0000 0110 1001 1001 1001 0110',
'm':'00000 00000 11110 10101 10101 10101 10101','t':'010 010 111 010 010 010 001',',':'00 00 00 00 00 01 01 10','.':'0 0 0 0 0 0 1',' ':'00 '*7,'@':'01110 10001 10111 10101 10111 10000 01111',
'S':'01111 10000 10000 01110 00001 00001 11110','D':'11110 10001 10001 10001 10001 10001 11110','W':'10001 10001 10001 10101 10101 11011 10001','G':'01111 10000 10000 10011 10001 10001 01111',
's':'0000 0000 0111 1000 0110 0001 1110','l':'10 10 10 10 10 10 01','b':'1000 1000 1110 1001 1001 1001 1110','ó':'0010 0100 0110 1001 1001 1001 0110',
'é':'0010 0100 0110 1001 1111 1000 0111','ú':'0010 0100 0000 1001 1001 1001 0111','ñ':'0101 1010 0000 1110 1001 1001 1001','u':'0000 0000 1001 1001 1001 1001 0111',
'p':'0000 0000 1110 1001 1001 1110 1000 1000','q':'0000 0000 0111 1001 1001 0111 0001 0001','v':'00000 00000 10001 10001 10001 01010 00100','x':'00000 00000 10001 01010 00100 01010 10001',
'y':'0000 0000 1001 1001 1001 0111 0001 0110','z':'0000 0000 1111 0001 0110 1000 1111','h':'1000 1000 1110 1001 1001 1001 1001','j':'01 00 01 01 01 01 01 10','w':'00000 00000 10001 10101 10101 10101 01010',
'C':'01111 10000 10000 10000 10000 10000 01111','E':'11111 10000 10000 11110 10000 10000 11111','F':'11111 10000 10000 11110 10000 10000 10000','K':'10001 10010 10100 11000 10100 10010 10001','L':'1000 1000 1000 1000 1000 1000 1111',
'M':'10001 11011 10101 10101 10001 10001 10001','N':'10001 11001 10101 10101 10011 10001 10001','O':'01110 10001 10001 10001 10001 10001 01110','P':'11110 10001 10001 11110 10000 10000 10000','Q':'01110 10001 10001 10001 10101 10010 01101',
'R':'11110 10001 10001 11110 10100 10010 10001','U':'10001 10001 10001 10001 10001 10001 01110','V':'10001 10001 10001 10001 10001 01010 00100','X':'10001 10001 01010 00100 01010 10001 10001','Y':'10001 10001 01010 00100 00100 00100 00100',
'J':'00111 00001 00001 00001 00001 10001 01110','S':'01111 10000 10000 01110 00001 00001 11110',
'0':'01110 10001 10011 10101 11001 10001 01110','1':'010 110 010 010 010 010 111','4':'00010 00110 01010 10010 11111 00010 00010','5':'11111 10000 11110 00001 00001 10001 01110','6':'01110 10000 10000 11110 10001 10001 01110','8':'01110 10001 10001 01110 10001 10001 01110',
'-':'000 000 000 111 000 000 000',':':'0 0 1 0 0 1 0'}
D={'0':'111 101 101 101 111','1':'010 110 010 010 111'}
n=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
def bmp(rows,x,y,p):
    o=''
    for r,row in enumerate(rows):
        c=0
        while c<len(row):
            if row[c]=='1':
                e=c
                while e<len(row) and row[e]=='1': e+=1
                o+=f'M{n(x+c*p)} {n(y+r*p)}h{n((e-c)*p)}v{n(p)}h-{n((e-c)*p)}z'; c=e
            else: c+=1
    return o
def text(s,f,x,y,p):
    o=''
    for ch in s:
        r=f[ch].split(); o+=bmp(r,x,y,p); x+=(max(map(len,r))+1)*p
    return o,x-p
W,H=1280,338
probe=text(NAME.upper(),A,0,0,1)[1]; name,_=text(NAME.upper(),A,0,0,W/probe)
L1='Sistemas, Backend, Desarrollo Web, Gestión.'; L2='Ingeniería Informática, ITBA.'; SUB=L1+' '+L2
s1,sw=text(L1,F,0,116,5); s2,_=text(L2,F,0,166,5); sub=s1+s2
# carril: ASCII real del nombre, 7 letras por fila
bits=''.join(f'{ord(c):08b}' for c in NAME); assert len(bits)==112
C,G,P=21,17,4; ROW=(254,308)
RUN=1600; X0=-60; T=26.0; v=2*RUN/T; GAP=205   # recorrido por fila, periodo, velocidad, distancia al bug
STILL=430; t0=(STILL-X0)/v                      # cuadro inicial
one=zero=''
bx=lambda i:(i%56)*C+(i%56//8)*G
els=[]
for i,b in enumerate(bits):
    x=bx(i); y=ROW[i//56]
    te=(x-X0-34)/v+(i//56)*T/2                  # instante en que la boca llega al bit
    hid=(i<56 and STILL-GAP<x+16 and x<STILL+36)
    els.append(f'<path class="b{b}{" h" if hid else ""}" style="animation-delay:{te-t0:.2f}s" d="{bmp(D[b].split(),x+3,y,P)}"/>')
hidepct=(GAP+49)/v/T*100
ch1='''0111111110
1111001111
1111001111
1111111111
1111110000
1111000000
1111110000
1111111111
1111111111
0111111110'''.split()
ch2='''0111111110
1111001111
1111001111
1111111111
1111111111
1111100000
1111111111
1111111111
1111111111
0111111110'''.split()
bug1='''00100000100
00010001000
01111111110
11011111011
11011111011
11111111111
01111111110
10101110101
10010001001
00100000100'''.split()
bug2='''00100000100
10010001001
11111111111
11011111011
11011111011
11111111111
01111111110
00101110100
01010001010
10000000001'''.split()
def spr(a,b,cls): return f'<g class="{cls}"><path class="f1" d="{bmp(a,0,0,P)}"/><path class="f2" d="{bmp(b,0,0,P)}"/></g>'
dy=ROW[1]-ROW[0]
def svg(ink,mut,c1,c0,cur,bug):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t">
<title id="t">Mateo Andrioli. {SUB}</title>
<style>
.b1{{fill:{c1}}}.b0{{fill:{c0}}}.h{{opacity:0}}.cur{{fill:{cur}}}.bug{{fill:{bug}}}.f2{{opacity:0}}
.go{{transform:translate({STILL}px,0)}}
@media (prefers-reduced-motion:no-preference){{
.b1,.b0{{opacity:1;animation:eat {T:g}s step-end infinite}}
.go{{animation:go {T:g}s linear -{t0:.2f}s infinite}}
.f1{{animation:f1 .36s step-end infinite}}.f2{{animation:f2 .36s step-end infinite}}
}}
@keyframes eat{{0%{{opacity:0}}{hidepct:.2f}%,100%{{opacity:1}}}}
@keyframes go{{0%{{transform:translate({X0}px,0);animation-timing-function:steps({RUN//8},end)}}50%{{transform:translate({X0+RUN}px,0);animation-timing-function:step-end}}50.001%{{transform:translate({X0}px,{dy}px);animation-timing-function:steps({RUN//8},end)}}100%{{transform:translate({X0+RUN}px,{dy}px)}}}}
@keyframes f1{{0%{{opacity:1}}50%,100%{{opacity:0}}}}
@keyframes f2{{0%{{opacity:0}}50%,100%{{opacity:1}}}}
</style>
<g shape-rendering="crispEdges">
<path fill="{ink}" d="{name}"/>
<path fill="{mut}" d="{sub}"/>
{chr(10).join(els)}
<g class="go"><g transform="translate(0 {ROW[0]-10})">{spr(ch1,ch2,'cur')}<g transform="translate({-GAP} 0)">{spr(bug1,bug2,'bug')}</g></g></g>
</g>
</svg>
'''
DARK=('#f0f6fc','#9198a1','#6ea8ff','#4a5361','#ffc53d','#ff5d7a')
LIGHT=('#1f2328','#59636e','#2b5fd9','#b6bec8','#c77700','#cf2350')
def save(nombre,f):
    for tema,c in (('dark',DARK),('light',LIGHT)): open(f'{OUT}/{nombre}-{tema}.svg','w').write(f(*c))
def wrap(w,h,titulo,cuerpo):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t">
<title id="t">{titulo}</title>
<g shape-rendering="crispEdges">
{cuerpo}
</g>
</svg>
'''
def ancho(s,f): return sum(max(map(len,f[c].split()))+1 if c!=' ' else 3+(f is A) for c in s)-1
def lineas(s,maximo):
    out=['']
    for w in s.split():
        t=(out[-1]+' '+w).strip()
        if ancho(t,F)<=maximo: out[-1]=t
        else: out.append(w)
    return out

# Dibujos de 12x12
MEDIA="""000011111100 000010101100 000011111100 000011111100 000011111100 000011111100 000111111100 011111111100 111111111000 111111110000 111111100000 011111000000"""
GLOBO="""011111111110 111111111111 111111111111 110011001100 110011001100 111111111111 111111111111 011111111110 000111000000 000110000000 000100000000 000000000000"""
COMILON="""001111111100 011111111110 111110011111 111110011110 111111111000 111111100000 111110000000 111111100000 111111111000 111111111110 011111111110 001111111100"""
LUNA="""000011110000 001111000000 011110000000 011100000000 111100000000 111100000000 111100000000 111110000001 011111000011 011111111110 001111111100 000011110000"""
CHIP="""001001001000 001001001000 011111111110 011111111110 111100001111 011100001110 011100001110 111100001111 011111111110 011111111110 000100100100 000100100100"""
FICHA="""000111111000 011111111110 011110011110 111100001111 111110011111 111110011111 111110011111 111110011111 111100001111 011110011110 011111111110 000111111000"""

CW,CH,M=410,212,18
def tarjeta(titulo,texto,tec,dibujo,color):
    L=lineas(texto,(CW-2*M)//2); assert len(L)<=4,(titulo,L)
    T=titulo.split('|')
    def f(ink,mut,c1,c0,cur,bug):
        k={'cur':cur,'bug':bug,'c1':c1}[color]; b=4
        # borde de píxeles con las esquinas escalonadas
        o=f'<path fill="{c0}" d="M{2*b} 0H{CW-2*b}V{b}H{2*b}zM{2*b} {CH-b}H{CW-2*b}V{CH}H{2*b}zM0 {2*b}H{b}V{CH-2*b}H0zM{CW-b} {2*b}H{CW}V{CH-2*b}H{CW-b}zM{b} {b}h{b}v{b}h-{b}zM{CW-2*b} {b}h{b}v{b}h-{b}zM{b} {CH-2*b}h{b}v{b}h-{b}zM{CW-2*b} {CH-2*b}h{b}v{b}h-{b}z"/>'
        o+=f'\n<path fill="{k}" d="{bmp(dibujo.split(),M,M,4)}"/>'
        y=M+(48-(21*len(T)+6*(len(T)-1)))//2
        for t in T: o+=f'\n<path fill="{ink}" d="{text(t,A,M+62,y,3)[0]}"/>'; y+=27
        for n_,l in enumerate(L): o+=f'\n<path fill="{mut}" d="{text(l,F,M,82+22*n_,2)[0]}"/>'
        if tec: o+=f'\n<path fill="{c1}" d="{text(tec,F,M,178,2)[0]}"/>'
        return wrap(CW,CH+6,titulo.replace('|',' '),o)
    return f
def rotulo(t):
    return lambda ink,*_: wrap(ancho(t,A)*3,21,t,f'<path fill="{ink}" d="{text(t,A,0,0,3)[0]}"/>')
def linea(ink,mut,c1,c0,cur,bug): return wrap(836,4,'Línea divisora',f'<path fill="{c0}" d="M0 0h836v4H0z"/>')
def parrafo(t,filas):
    # columna del ancho de una tarjeta: dos en computadora, una en celular
    L=lineas(t,CW//2-4); assert len(L)<=filas,L
    return lambda ink,*_: wrap(CW,filas*24,t,'\n'.join(f'<path fill="{ink}" d="{text(l,F,0,2+24*n_,2)[0]}"/>' for n_,l in enumerate(L)))
def enlace(t):
    w=ancho(t,F)*2
    return lambda ink,mut,c1,*_: wrap(w+18,24,t,f'<path fill="{c1}" d="{text(t,F,0,2,2)[0]}M0 20h{w}v2h-{w}z"/>')
def etiqueta(t):
    w=ancho(t,F)*2+20
    return lambda ink,mut,c1,c0,*_: wrap(w+4,36,t,f'<path fill="{c0}" d="M2 0H{w-2}v2H2zM2 28H{w-2}v2H2zM0 2h2v26H0zM{w-2} 2h2v26h-2z"/><path fill="{c1}" d="{text(t,F,10,8,2)[0]}"/>')

save('banner',svg)
save('linea',linea)
save('presentacion-1',parrafo('Estudiante de 4to año de Ingeniería Informática en ITBA Universidad, con enfoque en sistemas operativos, desarrollo backend y diseño web. Tengo un perfil puente entre lo técnico, el trabajo en equipo utilizando habilidades blandas y el aprendizaje autodidacta.',8))
save('presentacion-2',parrafo('Estoy buscando una oportunidad de pasantía en una organización que me ayude a aprender, explorar nuevas tecnologías y mejorar mis habilidades técnicas.',4))
for k,t in (('portfolio','Portfolio'),('linkedin','LinkedIn'),('email','mandrioli@itba.edu.ar')): save('enlace-'+k,enlace(t))
for t in ('Python','TypeScript','Node.js','PostgreSQL','C','Java','Kotlin','Vue.js','Assembly'): save('stack-'+t.lower().replace('.',''),etiqueta(t))
save('titulo-proyectos',rotulo('PROYECTOS'))
save('titulo-stack',rotulo('STACK'))
TARJETAS={ # archivo: (título, descripción de hasta 4 líneas, tecnologías, dibujo, color)
'estoisocks':('ESTOISOCKS','Proxy SOCKSv5 no bloqueante, con métricas y configuración en caliente. Sostuvo 5000 túneles simultáneos sin errores en las pruebas.','C, epoll, Sockets, pthreads',MEDIA,'bug'),
'storyscript':('STORYSCRIPT','Un lenguaje para escribir novelas visuales, con su compilador y un reproductor para jugarlas.','C, Flex, Bison, Raylib',GLOBO,'c1'),
'chompchamps':('CHOMPCHAMPS','Juego de tablero donde cada jugador es un proceso. Trae cinco IAs y se puede jugar con el teclado.','C, POSIX, IPC, Docker',COMILON,'cur'),
'laboratorio':('SUEÑO Y|MEMORIA','Software libre del laboratorio del ITBA para analizar registros de sueño. Un modelo sugiere las fases y el investigador las confirma.','Python, PySide6, MNE, SciPy',LUNA,'c1'),
'mass-os':('MASS OS','Kernel x86-64 que arranca sin sistema operativo debajo: memoria, procesos, semáforos, pipes y shell propia.','C, Assembly, QEMU',CHIP,'bug'),
'mas-proyectos':('VER TODOS','Casa inteligente, dibujo en JavaFX, juegos para un Game Stick y el resto de mis repositorios.','',FICHA,'cur'),
}
for k,v in TARJETAS.items(): save('proyecto-'+k,tarjeta(*v))
