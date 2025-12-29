import streamlit as st
import pandas as pd
st.write(
    """
    # Günaydın
    Hello World, Ini Project Streamlit Saya  
    **Putri Andini_4232401022**
    """
)

st.title("Tugas Pertemuan 12")
st.header("Aplikasi Nilai Ujian Mahasiswa")

# =========================
# SUBHEADER
# =========================
st.subheader("Data dan Visualisasi Nilai Ujian")

# =========================
# DESKRIPSI
# =========================
st.write("""
Aplikasi ini dibuat sebagai bagian dari tugas praktikum Python.  
Data ini bertujuan untuk memudahkan dosen dan mahasiswa dalam melihat hasil evaluasi ujian.
""")

st.caption("Studi kasus: Penyajian data nilai ujian mahasiswa berbasis web menggunakan Streamlit")

# =========================
# CONTOH KODE
# =========================
st.subheader("Kode Pengolahan Data Nilai")
st.code("""
nilai_ujian = [90, 85, 75, 85, 55, 60, 35, 89]
rata_rata = sum(nilai_ujian) / len(nilai_ujian)
print("Rata-rata nilai:", rata_rata)
""", language="python")

# =========================
# DATAFRAME
# =========================
st.subheader("Tabel Nilai Ujian Mahasiswa")

data = {
    "Nama Mahasiswa": ["Cinta", "Budi", "Andia", "Putri", "Andini", "Riko", "Dino", "Bintang"],
    "Nilai Ujian": [90, 85, 75, 85, 55, 60, 35, 89]
}

df = pd.DataFrame(data)

# Tambah kolom Status
df["Status"] = df["Nilai Ujian"].apply(
    lambda x: "Lulus" if x >= 60 else "Tidak Lulus"
)

st.dataframe(df, hide_index=True)

# =========================
# CONTOH KODE PENILAIAN
# =========================
st.subheader("Contoh Kode Penilaian")
st.code("""
nilai = 75
status = "Lulus" if nilai >= 60 else "Tidak Lulus"
""", language="python")

# =========================
# METRIC
# =========================
rata_rata = df["Nilai Ujian"].mean()
st.metric("Rata-rata Nilai Ujian", f"{rata_rata:.2f}")

# =========================
# GRAFIK (TANPA MATPLOTLIB)
# =========================
st.subheader("Grafik Nilai Ujian Mahasiswa")
st.write("### Data Display: Chart")

st.bar_chart(
    df.set_index("Nama Mahasiswa")["Nilai Ujian"]
)

# =========================
# PENUTUP
# =========================
st.write(
    """
    # Görüşürüz 👋  
    **Project Streamlit Tugas Pertemuan 12**  
    Putri Andini_4232401022
    """
)
