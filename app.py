import streamlit as st
import pandas as pd

# Uygulama Ayarları
st.set_page_config(page_title="İnciroğlu Otomotiv | Müşteri Takip Sistemi", layout="wide")

# Kenar Çubuğu
st.sidebar.title("İnciroğlu Otomotiv")
st.sidebar.subheader("Müşteri Takip Sistemi")
st.sidebar.markdown("---")

# Ana Başlık
st.title("Müşteri Takip Sistemi")

# 1. Müşteri Giriş Formu
with st.form("musteri_formu", clear_on_submit=True):
    st.subheader("📝 Yeni Müşteri Notu Ekle")
    
    col1, col2 = st.columns(2)
    isim = col1.text_input("Müşteri İsim Soyisim")
    
    tum_modeller = [
        "BMW 1 Serisi", "BMW 2 Serisi", "BMW 3 Serisi", "BMW 4 Serisi", 
        "BMW 5 Serisi", "BMW 7 Serisi", "BMW i4", "BMW i5", 
        "BMW iX3 50 xDrive", "BMW iX", "BMW i7",
        "BMW X1", "BMW X2", "BMW X3", "BMW X5", "BMW X7"
    ]
    model = col2.selectbox("İlgilendiği Model", tum_modeller)
    
    col3, col4 = st.columns(2)
    danismanlar = ["Çavuş Karakaya", "Furkan Benli", "Raife Karakız", "M.Tugay Karsantı"]
    danisman = col3.selectbox("İlgilenen Danışman", danismanlar)
    durum = col4.selectbox("Satış Durumu", ["Beklemede", "Satış Gerçekleşti", "Kaybedildi"])
    
    ozet = st.text_input("Son Görüşme Özeti (Tek Cümle)")
    
    submit = st.form_submit_button("➕ Kaydet")

# 2. Durum Paneli (Sekmeler)
st.markdown("---")
st.header("📊 Müşteri Durum Paneli")

tab1, tab2, tab3 = st.tabs(["✅ Satış Gerçekleşti", "⏳ Beklemede", "❌ Kaybedildi"])

# Not: Gerçek verileri bağlamak için buraya pandas dataframe işlemleri eklenecektir.
with tab1:
    st.info("Satış Gerçekleşen müşteriler burada listelenecektir.")
with tab2:
    st.info("Beklemede olan müşteriler burada listelenecektir.")
with tab3:
    st.info("Kaybedilen müşteriler burada listelenecektir.")

# Hatırlatıcı Hatırlatması
st.sidebar.markdown("---")
st.sidebar.warning("⏱️ Hatırlatıcı: 3 günde bir düzenli takip yapmayı unutmayın!")