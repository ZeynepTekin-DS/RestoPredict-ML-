import streamlit as st
import pandas as pd
import numpy as np
import joblib
from datetime import datetime

# Sayfa Ayarları
st.set_page_config(page_title="TFI Tahmin", layout="centered")

# Görsel
st.image("https://cdn.sanity.io/images/vzi1jds2/production/ae9301a3e28513823fb4a97e65b7ae964ef0b480-948x594.png?w=1920&q=85&fm=webp&fit=max", use_container_width=True)

st.title("Restoran Gelir Tahmin Sistemi")

@st.cache_resource
def load_model():
    # Modelini ve eğitimde kullandığın sütun isimlerini yükle
    return joblib.load('restaurant_revenue_rf_models.joblib')

try:
    models = load_model()
    # Modelin eğitimde gördüğü gerçek sütun isimlerini alıyoruz (Hatanın kökten çözümü)
    # İlk modelin özelliğini kontrol edelim
    trained_features = models[0].feature_names_in_
except Exception as e:
    st.error(f"Model yüklenirken hata oluştu: {e}")

# FORM - SADECE BİLİNENLER
with st.form("prediction_form"):
    col1, col2 = st.columns(2)
    with col1:
        open_date = st.date_input("Açılış Tarihi", value=datetime(2010, 1, 1))
        city_group = st.selectbox("Şehir Tipi", ["Big Cities", "Other"])
    with col2:
        type_ = st.selectbox("Restoran Tipi", ["FC", "IL", "DT", "MB"])
    
    st.info("P-Faktörleri ve demografik veriler sistem tarafından optimize ediliyor...")
    submit_button = st.form_submit_button("Geliri Hesapla")

if submit_button:
    # 1. Kullanıcıdan alınan veriler
    days_open = (datetime.now() - datetime.combine(open_date, datetime.min.time())).days
    year = open_date.year
    month = open_date.month
    
    # 2. Tüm sütunları 0 (veya ortalama 4.0) olarak başlat
    # Modelin beklediği TÜM sütunları içeren boş bir DataFrame oluşturuyoruz
    input_df = pd.DataFrame(columns=trained_features)
    input_df.loc[0] = 4.0  # P değerleri için varsayılan 4.0
    
    # 3. Bilinen değerleri ilgili sütunlara yerleştir
    # Burada modelin eğitimdeki isimlerini dinamik olarak kontrol ediyoruz
    if 'Days_Open' in trained_features: input_df['Days_Open'] = days_open
    if 'Year' in trained_features: input_df['Year'] = year
    if 'Month' in trained_features: input_df['Month'] = month
    
    # One-hot encoding sütunlarını hata almayacak şekilde eşliyoruz
    for col in trained_features:
        if "City Group" in col and city_group in col:
            input_df[col] = 1
        elif "Type" in col and type_ in col:
            input_df[col] = 1
        elif col in ['City Group_Other', 'Type_DT', 'Type_FC', 'Type_IL', 'Type_MB']:
            # Eğer seçilmediyse bu sütunları 0 yap
            if col not in input_df.columns: input_df[col] = 0

    # 4. Tahmin
    try:
        # Modellerin tahmin ortalamasını al
        preds_transformed = np.mean([m.predict(input_df) for m in models], axis=0)
        
        # log(sqrt(y)) tersine çevirme
        final_prediction = np.square(np.exp(preds_transformed))
        
        st.balloons()
        st.metric(label="Tahmini Yıllık Gelir", value=f"{final_prediction[0]:,.2f} TL")
        
    except Exception as e:
        st.error(f"Tahmin Hatası: {e}")
        st.write("Modelin beklediği sütunlar:", list(trained_features))