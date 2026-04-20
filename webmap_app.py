# package imports
import streamlit as st
import geopandas as gpd
import seaborn as sns
import matplotlib.pyplot as plt

# Add webapp header
st.title("GE120-1A-ME6 Webmap App")

# file path to the spatial data input
gis_path = ('computedrisk.geojson')

# Function to load GeoJSON file and cache the data
@st.cache_data
def load_geojson(file_path):
    return gpd.read_file(file_path)

# Load the GeoJSON file
gdf = load_geojson(gis_path)
gdf = gdf.to_crs(epsg=4326)

# User selects columns from a multi-selection widget
selected_cols = st.multiselect("Select columns to view:",
                                gdf.columns.drop('geometry'),
                                default=list(['OBJECTID', 'Planning Areas', 'Computed Risk']))

# Display the subset
st.dataframe(gdf[selected_cols])

# Adds a line separator
st.divider()

# --- MAP SECTION ---

# Dropdown: column to map
col_toplot = st.selectbox("Select attribute to map",
    gdf.columns.drop(['OBJECTID', 'Planning Areas', 'Region', 'geometry']),
    index=11,
)

# Dropdown: classification scheme
class_mode = st.selectbox("Select classification scheme",
    ['BoxPlot', 'EqualInterval', 'FisherJenks', 'HeadTailBreaks',
     'NaturalBreaks', 'Quantiles', 'StdMean'],
    index=5,
)

# Dropdown: number of classes
num_class = st.selectbox("Select number of classes",
    list(range(1, 11)),
    index=5,
)

# Dropdown: color ramp
color_ramp = st.selectbox("Select color ramp",
    ['Blues', 'Greens', 'Reds', 'Purples', 'Oranges', 'Greys',
     'YlOrRd', 'YlOrBr', 'YlGnBu', 'YlGn', 'OrRd', 'PuRd',
     'RdPu', 'BuPu', 'GnBu', 'PuBu', 'PuBuGn', 'BuGn',
     'viridis', 'plasma', 'inferno', 'magma', 'cividis',
     'coolwarm', 'RdYlGn'],
    index=2,
)

# This creates the figure object for the map
fig1, ax1 = plt.subplots()

# Map the selected column of the geodataframe using plot() method
gdf.plot(column=col_toplot,
         scheme=class_mode,
         k=num_class,
         legend=True,
         legend_kwds={'loc': 'lower right'},
         cmap=color_ramp,
         aspect=1,
         ax=ax1)

st.pyplot(fig1)

# Adds a line separator
st.divider()

# --- REGRESSION PLOT SECTION ---

# Dropdown: X value for regplot
numeric_cols = gdf.columns.drop(['OBJECTID', 'Planning Areas', 'Region', 'geometry'])

reg_x = st.selectbox("Select X value",
    numeric_cols,
    index=list(numeric_cols).index('Computed Risk'),
)

# Dropdown: Y value for regplot
reg_y = st.selectbox("Select Y value",
    numeric_cols,
    index=list(numeric_cols).index('Population 2020'),
)

# This creates the figure object for the chart
fig2, ax2 = plt.subplots()

# Generate the regplot
sns.regplot(ax=ax2, data=gdf, x=reg_x, y=reg_y)
st.pyplot(fig2)
