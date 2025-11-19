# app.py
import streamlit as st

# --- Konfigurasi Halaman ---
st.title("Aplikasi Pengecekan Nilai Otomatis")
st.markdown("Masukkan nilai (0-100) untuk mengetahui grade Anda.")

# --- 1. Input menggunakan Widget Streamlit ---
# Mengganti input() dengan st.number_input
nilai = st.number_input(
    "Masukkan nilai Anda:",
    min_value=0.0,
    max_value=100.0,
    step=0.1,
    value=75.0, # Nilai default
    format="%.2f"
)

# --- 2. Tombol untuk Menjalankan Logika ---
if st.button("Cek Grade"):
    # --- 3. Logika Pengecekan Nilai (Sama seperti program asli) ---

    # Cek nilai tidak valid (di luar rentang 0-100)
    if nilai > 100 or nilai < 0:
        # Mengganti print() dengan st.error (output Streamlit)
        st.error(f"Nilai Anda {nilai} tidak valid (di luar rentang 0-100)")
        
    # Cek Nilai A (85-100)
    elif nilai >= 85:
        st.success(f"🎉 **Nilai Anda A**")
        
    # Cek Nilai B (70-84.99...)
    elif nilai >= 70:
        st.info(f"✨ **Nilai Anda B**")
        
    # Cek Nilai C (55-69.99...)
    elif nilai >= 55:
        st.warning(f"🔔 **Nilai Anda C**")
        
    # Cek Nilai D (40-54.99...)
    elif nilai >= 40:
        st.info(f"🔸 **Nilai Anda D**")
        
    # Sisanya adalah Nilai E (0-39.99...)
    else:

        st.error(f"❌ **Nilai Anda E**")
