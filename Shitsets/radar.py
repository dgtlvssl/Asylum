import io
import math

from configuration import background_color,grid_color,text_color,text_secondary_color,max_radar_val
from matplotlib.figure import Figure
from Reference.balance import Rarity_base as Rarity
from Reference.stats import Stats
#angles start from pi/2 and adds a section per stat so, pi/2 - 2pi/(i/n) for i in {0,1,2...,n-1} where n is length of stats
#idfk why I wrote this
n = 8

angles = [(math.pi/2) - (2 * math.pi)*i/n for i in range(n)]
def draw_radar(char):
    vals = tuple(char[stat] for stat in Stats)
    return render(char["Username"],char["Rarity"],vals)


def render(name,rarity,values: tuple):
    col = Rarity[rarity].color

    fig = Figure(figsize=(6.5,6.2), facecolor=background_color)
    axes = fig.add_axes((0.0,0.0,1,0.9))
    axes.set(xlim=(-1.45, 1.45), ylim=(-1.4, 1.4), aspect="equal")
    axes.axis("off")
    for lvl in (0.2,0.4,0.6,0.8,1.0): #Ill change this to use config vals later (it basically decides how many sections there are)
        axes.plot(*ring([lvl] * n), color=grid_color,linewidth=1.5 if lvl==1 else 0.85)
    for angl in angles:
        axes.plot([0,math.cos(angl)],[0,math.sin(angl)],color=grid_color,linewidth=0.85)
    x,y = ring([min(val, max_radar_val)/ max_radar_val for val in values])
    axes.fill(x,y,color=col,alpha=0.45)
    axes.plot(x,y,color=col, linewidth=1.4,marker="o",markersize=5)
    for stat, val, angl in zip(Stats,values,angles):
        x,y = 1.14 * math.cos(angl), 1.14 * math.sin(angl)
        side = "center" if abs(x) < 0.1 else "left" if x > 0 else "right"
        axes.text(x, y + 0.045, stat, color=text_secondary_color, fontsize=12, ha=side, va="center")
        axes.text(x, y - 0.065, str(val), color=text_color, fontsize=15, fontweight="bold",ha=side, va="center")
    fig.text(0.5, 0.945, name, color=text_color, fontsize=min(26, 420 / max(len(name), 1)),fontweight="bold", ha="center", va="center", parse_math=False)
    fig.text(0.5, 0.895, rarity.upper(), color=col, fontsize=13, fontweight="bold",ha="center", va="center")
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=120)
    return buffer.getvalue()


def ring(segments):
    x = [segment * math.cos(angle) for segment, angle in zip(segments,angles)]
    y = [segment * math.sin(angle) for segment, angle in zip(segments,angles)]
    return x+[x[0]], y + [y[0]]
