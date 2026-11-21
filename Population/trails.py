import geodatasets
import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import MultipleLocator

path_to_data = "./data/USA_Census_Counties_-2455842672934463084.gpkg"

colorado_data = gpd.read_file(path_to_data, where="STATE_NAME='Colorado'")

#population_data = gpd.read_file(path_to_data, columns=["County Name", "POPULATION_2020"], rows=slice(245, 309))
#print(population_data)
with pd.option_context("display.max_columns", None, "display.max_colwidth", None):
    print(colorado_data.head())


layers = gpd.list_layers(path_to_data)
print(layers)

layer_names = ["Place", "State", "Suffixed Blocks", "County Subdivision", "Census Tract", "Block Group", "Block20",
               "County"]

# Plot the counties
fig, ax = plt.subplots(figsize=(10, 10))
#colorado_data.plot(ax=ax, color="lightgrey", edgecolor="black", alpha=0.7)
colorado_data.plot(ax=ax, edgecolor="black", alpha=0.7, column="POPULATION", legend="True")

ax.xaxis.set_major_locator(MultipleLocator(0.5))
ax.yaxis.set_major_locator(MultipleLocator(0.2))

plt.title("Colorado", fontsize=16)
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.grid()
plt.show()

#print(geodatasets.data)