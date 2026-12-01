from pathlib import Path
import pandas as pd
import streamlit as st

st.title("Penjualan Kantin")
st.caption("Aplikasi untuk memantau penjualan kantin secara real-time.")

# Membaca dataset dan menghitung omzet penjualan
data = pd.read_csv(
    Path(__file__).with_name("penjualan_kantin.csv"),
    parse_dates=["tanggal"]
)

data["omzet"] = data["harga_satuan"] * data["jumlah"]

# Filter di sidebar
periode = st.sidebar.date_input(
    "Pilih periode tanggal",
    value=(data["tanggal"].min().date(), data["tanggal"].max().date())
)

if len(periode) != 2:
    st.info("Silakan pilih periode tanggal yang valid.")
    st.stop()

data = data[data["tanggal"].dt.date.between(periode[0], periode[1])]

if data.empty:
    st.warning("Tidak ada data penjualan pada periode ini.")
    st.stop()

# Dua metrik utama: omzet penjualan
kolom1, kolom2 = st.columns(2)

omzet = f"Rp {data['omzet'].sum():,.0f}".replace(",", ".")

kolom1.metric("Omzet Penjualan", omzet)
kolom2.metric("Jumlah Penjualan", f"{data['jumlah'].sum()} unit")

# Grafik dan tabel penjualan
st.subheader("Omzet Per Hari")
st.line_chart(data.groupby("tanggal")["omzet"].sum())

st.subheader("Rincian Penjualan")
st.dataframe(data, hide_index=True)