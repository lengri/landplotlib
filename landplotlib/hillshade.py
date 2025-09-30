import matplotlib.pyplot as plt
import matplotlib as mpl
from .colorbars import terrain_cmap
from landlab import RasterModelGrid

def create_hillshade(
    grid: RasterModelGrid,
    field_name,
    vmin,
    vmax,
    azimuth: float = 315,
    altitude: float = 45
):
    
    z = grid.at_node[field_name]
    
    light = mpl.colors.LightSource(azdeg=azimuth, altdeg=altitude)
    
    zshade = light.shade(z, cmap=terrain_cmap, vmin=vmin, vmax=vmax)
    
    return zshade
    
    