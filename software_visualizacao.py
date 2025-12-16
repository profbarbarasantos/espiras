#%%
import numpy as np
import magpylib as magpy
import pyvista as pv


#Primeiro, define-se o numero de lados do poligono e seu perimetro

N = int(input("Qual e o numero de lados (numero inteiro)? "))
Ltotal = float(input("Qual e o perimetro [em m]? "))
I = float(input("Qual e a corrente (em A)? "))

Linterno = Ltotal/N
angulo = (N-2)*np.pi/N
altura = Linterno/(2*np.tan(np.pi/N))
R = Linterno/(2*np.sin(np.pi/N))


#Segundo, cria-se poligono e resolve-se o sistema usando o MagPyLib

vertices = np.zeros([N+1,3])
for i in range(0,N):
    x = R*np.cos(i*angulo)*(-1)**(i)
    y = R*np.sin(i*angulo)*(-1)**(i)
    vertices[i,0] = x
    vertices[i,1] = y

vertices[N,0] = vertices[0,0]
vertices[N,1] = vertices[0,1]


fio = magpy.current.Polyline(current=I, vertices = vertices)


#Terceiro, cria-se a grade com os pontos onde o campo e calculado
#e calcula-se o campo

grid = pv.ImageData(
    dimensions = (50,50,50),
    spacing = (Ltotal/100,Ltotal/100,Ltotal/100),
    origin = (-Ltotal/4,-Ltotal/4,-Ltotal/4),
)

grid["B"] = fio.getB(grid.points)

#Quarto, calculam-se as linhas de campo

#Disc cria a origem das linhas de campo
#r_res e c_res sao numero de pontos na direcao radial e circunferencial 

semente = pv.Disc(inner = Ltotal/100, outer = 5*Ltotal, r_res = 25, c_res = 25)
linhas = grid.streamlines_from_source(
    semente, vectors="B",max_step_length=Ltotal/10, integration_direction="both"
)

#Entao, cria-se o grafico
grafico = pv.Plotter()

#Mostra o fio
magpy.show(fio,canvas = grafico,units_length='m',backend='pyvista')

#Configuracao da legenda
legend_arcs = {
    "title": "B (T)",
    "title_font_size": 14,
    "color":"black",
    "position_y": 0.10,
    "vertical":False,
}

#Configuracao das linhas de campo
grafico.add_mesh(
    linhas.tube(radius=2*Ltotal/1000),
    cmap="bwr",
    scalar_bar_args=legend_arcs,
)

#Configuracao da camera e geracao de grafico
grafico.camera.position = (0.15,0.15,0.15)
grafico.show()
# %%
