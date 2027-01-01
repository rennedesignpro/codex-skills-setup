import cadquery as cq

# Organizador de mesa com divisória removível, mm
largura, fundo, altura = 100, 64, 26
parede, base, raio = 2.4, 3, 8
folga, esp = 0.35, 2
y = fundo - 2*parede
corpo = cq.Workplane("XY").box(largura,fundo,altura,centered=(True,True,False)).edges("|Z").fillet(raio)
corpo = corpo.faces(">Z").shell(-parede)
# A base da bandeja tem a mesma espessura das paredes
for lado in [-1,1]:
    for ponta in [-1,1]:
        guia = cq.Workplane("XY").box(base,4,altura-parede).translate(
            (lado*(esp/2+folga+base/2),ponta*(y/2-2),(altura+parede)/2))
        corpo = corpo.union(guia)
div = cq.Workplane("XY").box(esp,y-2*folga,altura-parede).translate((0,0,(altura+parede)/2))
parts = {"Bandeja":corpo, "Divisoria":div}
