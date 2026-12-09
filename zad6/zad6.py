import geopandas as gpd # zamiast ciagle pisac to geopandas mozemy sobie skrocic dzieki temu do gpd
import matplotlib.pyplot as plt # analogicznie jak wyzej

# 1. Wczytanie pliku SHP
gdf = gpd.read_file("gminy_LAUEurostat2024.shp") # tutaj musisz uzyc typowo z biblioteki funkcji (python jej nie ma), zeby odczytac ten plik

# 2. Obliczenie liczby obiektów, zapis do zmiennej i wyświetlenie na ekranie
liczba_obiektow = len(gdf) # tutaj Ci daje dlugosc
print(f"Liczba obiektów (gmin): {liczba_obiektow}") # wyswietla dlugosc

# 3. Znalezienie najmniejszej powierzchniowo gminy
indeks_min = gdf["POW_KM2"].idxmin() # tutaj sie okazuje ze idxmin zwroci Ci ta najmniejsza ale aby jej adres
najmniejsza_gmina = gdf.loc[indeks_min] #tutaj dopiero masz jakby 
print(
    f"Najmniejsza powierzchniowo gmina: {najmniejsza_gmina["LAU_NAME"]} "
    f"(GISCO_ID: {najmniejsza_gmina['GISCO_ID']}, "
    f"powierzchnia: {najmniejsza_gmina["POW_KM2"]} km2)"
)

# 4. Obliczenie gęstości zaludnienia (os./km2) i zapis w polu GESTOSC
gdf["GESTOSC"] = gdf["LUDNOSC"] / gdf["POW_KM2"]

# 5. Wyświetlenie warstwy gmin według gęstości zaludnienia
ax = gdf.plot(
    column="GESTOSC",
    legend=True,
    legend_kwds={"label": "Gęstość zaludnienia [os./km²]"},
    cmap="YlOrRd",
    edgecolor="grey",
    linewidth=0.1,
    figsize=(10, 8),
    missing_kwds={"color": "lightgrey", "label": "Brak danych"},
)
ax.set_title("Gęstość zaludnienia gmin w Polsce")
ax.set_xlabel("Długość geograficzna [°]")
ax.set_ylabel("Szerokość geograficzna [°]")
plt.tight_layout()
plt.show()

# 6. Zapis warstwy wynikowej do pliku Nazwisko_gminy.shp
gdf.to_file("Borowinska_gminy.shp", encoding="utf-8")