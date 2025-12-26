import streamlit as st
import pandas as pd
import pydeck as pdk
import plotly.express as px


st.set_page_config(page_title="Dünya Deprem Analizi", layout="wide")

st.markdown("""
# Dünya Deprem Analizi                                                              

**Proje Açıklaması**: Bu Streamlit uygulaması, 2016-2024 yılları arasına ait dünya çapındaki deprem verilerini interaktif şekilde görselleştirmek ve analiz etmek için geliştirilmiştir.
            
**Geliştirici**: Yusuf Göktepe

**Veri Kaynağı**: [Kaggle - Earthquakes Dataset](https://www.kaggle.com/datasets/stealthtechnologies/earthquakes-dataset) | **Yazar**: [stealthtechnologies](https://www.kaggle.com/stealthtechnologies)

**Temel Özellikler**:
- 🗺️ İnteraktif harita üzerinde depremleri konum ve büyüklüğe göre görselleştirme
- 📊 Yıl, magnitude aralığı ve kıta'ya göre dinamik filtreleme
- 📈 Magnitude ile derinlik arasındaki ilişkiyi scatterplot ile analiz etme
- 🥧 Kıtalara göre deprem dağılımını pie chart ile inceleme
- 🎨 Magnitude seviyesine göre renk kodlu gösterim
            
**Önemli Bilgilendirme**: Uygulamadaki analizler ve görselleştirmeler, sağlanan veri setine dayanmaktadır. Veri setindeki eksiklikler veya hatalar, analiz sonuçlarını etkileyebilir. Kullanıcıların bu durumu göz önünde bulundurmaları önemle tavsiye edilir.
""")

# Veri Yükleme
df = pd.read_csv("data/data.csv")

# Veri Ön İşleme Kordinat
def convert_coord(coord):
    try:
        value, direction = coord.split()
        value = float(value)
        if direction in ["S", "W"]:
            value = -value
        return value
    except:
        return None
    
df["Latitude"] = df["Latitude"].apply(convert_coord)
df["Longitude"] = df["Longitude"].apply(convert_coord)

# Tarih Sütununu Dönüştürme ve Yıl Sütunu Ekleme
df["Date"] = pd.to_datetime(df["Date"], format="%d/%m/%Y", errors="coerce")
df["Year"] = df["Date"].dt.year
df["DateStr"] = df["Date"].dt.strftime("%d/%m/%Y")

# Veri Türü Dönüşümleri ve Temizlik
df["Depth (km)"] = pd.to_numeric(df["Depth (km)"], errors="coerce")

df = df[pd.to_numeric(df["Magnitude"], errors="coerce") < 10]

df = df.dropna(subset=["Latitude","Longitude","Magnitude"])

# Kıta Normalizasyonu

continent_mapping = {
    "Mindanao, Philippine": "Asia",
    "Near Coast of Venezuela": "North America",
    "Near East Coast of Honshu, japan": "Asia",
    "Near East Coast of Honshu, Japan": "Asia",
    "Near Coast of Peru": "South America",
    "Afghanistan-Tajikistan Border Region": "Asia",
    "Luzon, Philippines": "Asia",
    "Tonga Islands": "Oceania",
    "Crete, Greece": "Europe",
    "West Papua, Indonesia": "Asia",
    "Sakhalin, Russia": "Asia",
    "South of Fiji Islands": "Oceania",
    "Turkmenistan": "Asia",
    "Kyrgyzstan-Xinjiang Border Region": "Asia",
    "Southern Sumatra, Indonesia": "Asia",
    "Southern Xinjiang, China": "Asia",
    "Southeastern Afghanistan": "Asia",
    "Afghanistan-Tajikstan Border Region": "Asia",
    "Vanuatu Islands Region": "Oceania",
    "Northwestern Kashmir": "Asia",
    "Northwestern Kahmir": "Asia",
    "Xizang, China": "Asia",
    "Northern and Central Iran": "Asia",
    "Santa Cruz Islands": "Oceania",
    "Northwestern Caucasus": "Europe",
    "Mariana Islands": "Oceania",
    "Komandorsky Islands Region": "Asia",
    "Fiji Island Region": "Oceania",
    "Tajikistan": "Asia",
    "Southern Xizang, China": "Asia",
    "Tajikistan-Xinjiang Border Region": "Asia",
    "Mid Indian Ridge": "Africa",
    "South sandwich islands Region": "South America",
    "Kyrgyzstan": "Asia",
}


def normalize_region(region):
    if pd.isna(region):
        return None
    
    for key, continent in continent_mapping.items():
        if key.lower() in region.lower():
            return continent
    
    region_lower = region.lower()
    if any(x in region_lower for x in ["africa", "egypt", "south africa", "sahara", "west africa"]):
        return "Africa"
    elif any(x in region_lower for x in ["asia", "japan", "china", "india", "iran", "afghanistan", "tajikistan"]):
        return "Asia"
    elif any(x in region_lower for x in ["europe", "greece", "russia", "caucasus", "mediterranean"]):
        return "Europe"
    elif any(x in region_lower for x in ["america", "venezuela", "peru", "chile", "argentina", "brazil", "mexico", "california"]):
        if any(x in region_lower for x in ["north", "mexico", "california", "venezuela", "central"]):
            return "North America"
        else:
            return "South America"
    elif any(x in region_lower for x in ["fiji", "tonga", "samoa", "new zealand", "australia", "philippines", "indonesia"]):
        return "Oceania"
    else:
        return "Diğer"

df["Continent"] = df["Region"].apply(normalize_region)

# Yıl Filtreleme
years = sorted(df["Year"].dropna().unique())
default_year = years[0] if len(years) > 0 else None
selected_year = st.session_state.get("filter_year", default_year)

# Magnitude Filtreleme
default_mag = (5.0, 7.0)
mag_default = st.session_state.get("filter_mag", default_mag)
min_mag, max_mag = mag_default


# Kıta Filtreleme
continents = ["Hepsi"] + sorted([c for c in df["Continent"].dropna().unique() if c != "Diğer"])
selected_continent = st.session_state.get("filter_continent", "Hepsi")

# Filtreleme Uygulama
filtered = df[
    (df["Year"] == selected_year) &
    (df["Magnitude"] >= min_mag) &
    (df["Magnitude"] <= max_mag)
]

# Kıta filtresi ekleme
if selected_continent != "Hepsi":
    filtered = filtered[filtered["Continent"] == selected_continent]

# Head Data Gösterimi
st.markdown("---")

st.markdown("## 📋 Veri Tablosu")


st.dataframe(filtered.head(10), use_container_width=True)
st.markdown("---")
# Harita Görselleştirme
st.markdown("## 🗺️ Dünya Haritası")

col1, col2, col3 = st.columns(3)

years = sorted(df["Year"].dropna().unique())

col1.selectbox("📅 Yıl Seç:", years, key="filter_year")

col2.slider("📊 Magnitude Aralığı:", 1.0, 9.0, (min_mag, max_mag), step=0.1, key="filter_mag")

col3.selectbox("🌍 Kıta Seç:", continents, key="filter_continent")

st.markdown("## 🗺️ Dünya Haritası")

def magnitude_color(m):
    if m < 4.0: return [120, 200, 255]
    if m < 5.0: return [0, 120, 255]
    if m < 6.0: return [255, 215, 0]
    if m < 7.0: return [255, 140, 0]
    return [255, 0, 0]

filtered["color"] = filtered["Magnitude"].apply(magnitude_color)

layer = pdk.Layer(
    "ScatterplotLayer",
    data=filtered,
    get_position='[Longitude, Latitude]',
    get_color='color',
    get_radius='Magnitude * 10000',
    pickable=True
)

view_state = pdk.ViewState(latitude=0, longitude=0, zoom=1.5)

tooltip = {
    "text": "Mag: {Magnitude}\nDepth: {Depth (km)} km\nRegion: {Region}\nTarih: {DateStr}"
}

r = pdk.Deck(
    layers=[layer],
    initial_view_state=view_state,
    tooltip=tooltip
)

st.pydeck_chart(r)

with st.expander("📊 Renk Skalası"):
    col_color1, col_color2, col_color3 = st.columns(3)
    with col_color1:
        st.markdown("🔵 **Açık Mavi**\n< 4.0")
    with col_color2:
        st.markdown("🔵 **Mavi**\n4.0-4.9")
    with col_color3:
        st.markdown("🟡 **Sarı**\n5.0-5.9")
    col_color4, col_color5 = st.columns(2)
    with col_color4:
        st.markdown("🟠 **Turuncu**\n6.0-6.9")
    with col_color5:
        st.markdown("🔴 **Kırmızı**\n≥ 7.0")



st.markdown("---")

st.markdown("## 🥧 Kıtalara Göre Deprem Dağılımı")

col_pie1, col_pie2 = st.columns(2)

with col_pie1:
    pie_year = st.selectbox("Yıl Seç:", sorted(df["Year"].dropna().unique()), key="pie_year")

with col_pie2:
    pie_mag_range = st.slider("Magnitude Aralığı:", 2.0, 9.0, (2.0, 9.0), step=0.1, key="pie_mag")

pie_data = df[
    (df["Year"] == pie_year) &
    (df["Magnitude"] >= pie_mag_range[0]) &
    (df["Magnitude"] <= pie_mag_range[1])
]

if len(pie_data) > 0:
    continent_counts = pie_data["Continent"].value_counts()
    fig_pie = px.pie(
        values=continent_counts.values,
        names=continent_counts.index,
        title=f"{pie_year} Yılı - Magnitude {pie_mag_range[0]:.1f}-{pie_mag_range[1]:.1f}",
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig_pie.update_traces(hovertemplate="<b>%{label}</b><extra></extra>")
    fig_pie.update_layout(height=600, font=dict(size=12), title_font_size=16)
    st.plotly_chart(fig_pie, config={"responsive": True})
    
    col_pie_stat1, col_pie_stat2, col_pie_stat3 = st.columns(3)
    with col_pie_stat1:
        st.metric("Kıta Sayısı", len(continent_counts))
    with col_pie_stat2:
        st.metric("En Çok", f"{continent_counts.index[0]}")
    with col_pie_stat3:
        st.metric("Toplam", continent_counts.sum())
else:
    st.warning("Seçilen filtreler için veri bulunamadı.")

st.markdown("---")

st.markdown("## 📈 Magnitude vs Derinlik Analizi")

scatter_year = st.selectbox("Yıl Seç:", sorted(df["Year"].dropna().unique()), key="scatter_year")
scatter_data = df[df["Year"] == scatter_year].dropna(subset=["Magnitude", "Depth (km)"])

if len(scatter_data) > 0:
    fig_scatter = px.scatter(
        scatter_data,
        x="Magnitude",
        y="Depth (km)",
        color="Magnitude",
        size="Magnitude",
        hover_data=["Region", "Date", "Continent"],
        title=f"{scatter_year} Yılı - Magnitude vs Derinlik",
        color_continuous_scale="Plasma",
        labels={"Magnitude": "Magnitude (Richter)", "Depth (km)": "Derinlik (km)"}
    )
    fig_scatter.update_layout(height=600, font=dict(size=12), title_font_size=16, showlegend=True)
    st.plotly_chart(fig_scatter, config={"responsive": True})
    
    col_scatter1, col_scatter2, col_scatter3 = st.columns(3)
    with col_scatter1:
        st.metric("Veri Noktası", len(scatter_data))
    with col_scatter2:
        st.metric("Max Magnitude", f"{scatter_data['Magnitude'].astype(float).max():.2f}")
    with col_scatter3:
        st.metric("Max Derinlik", f"{scatter_data['Depth (km)'].max():.1f} km")
else:
    st.warning(f"{scatter_year} yılı için veri bulunamadı.")
