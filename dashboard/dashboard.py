from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

st.set_page_config(
    page_title="Dashboard EDA UMKM Bananettes",
    page_icon="🍌",
    layout="wide",
)

# Cari folder Clean_doc otomatis (aman di root repo maupun subfolder Dashboard/)
BASE = Path(__file__).resolve().parent
CLEAN_DIR = next(
    (p for p in [BASE / "Clean_doc", BASE.parent / "Clean_doc", BASE] if (p / "bananettes_sales_daily_clean.csv").exists()),
    None,
)

if CLEAN_DIR is None:
    st.error("File dataset di folder 'Clean_doc' tidak ditemukan. Cek kembali posisi folder.")
    st.stop()


@st.cache_data
def get_datasets(folder: Path):
    sales = pd.read_csv(folder / "bananettes_sales_daily_clean.csv", parse_dates=["tanggal_transaksi"])
    waste_file = folder / "bananettes_waste_bulanan_clean.csv"
    waste = pd.read_csv(waste_file) if waste_file.exists() else pd.DataFrame(columns=["bulan", "nama_produk", "total_waste"])
    return sales, waste


sales_df, waste_df = get_datasets(CLEAN_DIR)

# --- SIDEBAR ---
st.sidebar.header("Filter Analisis")

min_dt = sales_df["tanggal_transaksi"].min().date()
max_dt = sales_df["tanggal_transaksi"].max().date()
picked_dates = st.sidebar.date_input("Periode Tanggal", value=(min_dt, max_dt), min_value=min_dt, max_value=max_dt)

if isinstance(picked_dates, (tuple, list)):
    start_dt = picked_dates[0]
    end_dt = picked_dates[1] if len(picked_dates) == 2 else picked_dates[0]
else:
    start_dt = end_dt = picked_dates

kategori_list = ["Semua"] + sorted(sales_df["kategori_order"].dropna().unique().tolist())
chosen_kat = st.sidebar.selectbox("Kategori Order", kategori_list)

st.sidebar.divider()
st.sidebar.link_button("Buka Web App SPK (Full-Stack)", "https://bananettes-spk.vercel.app")
st.sidebar.caption("Memerlukan login akun demo (akses tersedia melalui kanal terbatas pada dokumen pengumpulan).")

# Filter data penjualan
mask = (sales_df["tanggal_transaksi"].dt.date >= start_dt) & (sales_df["tanggal_transaksi"].dt.date <= end_dt)
df_view = sales_df.loc[mask].copy()
if chosen_kat != "Semua":
    df_view = df_view[df_view["kategori_order"] == chosen_kat]

# --- HEADER & KPI ---
st.title("🍌 Dashboard Analisis Penjualan UMKM Bananettes")
st.caption(f"Periode: {start_dt.strftime('%d %b %Y')} – {end_dt.strftime('%d %b %Y')} | Kategori: {chosen_kat}")

if df_view.empty:
    st.warning("Tidak ada transaksi pada filter yang dipilih.")
    st.stop()

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Terjual", f"{int(df_view['jumlah_terjual'].sum()):,} pcs".replace(",", "."))
k2.metric("Total Pendapatan", f"Rp{int(df_view['total_harga'].sum()):,.0f}".replace(",", "."))
k3.metric("Hari Aktif", f"{df_view['tanggal_transaksi'].nunique()} hari")
k4.metric("Total Waste (Jun–Okt)", f"{int(waste_df['total_waste'].sum())} pcs")

st.divider()

# --- 1. PRODUK TERLARIS, PENDAPATAN & PENJUALAN TERENDAH ---
st.subheader("1. Produk Terlaris, Kontribusi Pendapatan & Penjualan Terendah")
by_prod = df_view.groupby("nama_produk", as_index=False).agg(
    total_terjual=("jumlah_terjual", "sum"),
    total_pendapatan=("total_harga", "sum"),
)

col_l, col_r = st.columns(2)
with col_l:
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(data=by_prod.nlargest(10, "total_terjual"), x="total_terjual", y="nama_produk", color="#4C72B0", ax=ax)
    ax.set_title("Top 10 Produk Berdasarkan Volume Terjual")
    ax.set_xlabel("Jumlah Terjual (pcs)")
    ax.set_ylabel("")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

with col_r:
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(data=by_prod.nlargest(10, "total_pendapatan"), x="total_pendapatan", y="nama_produk", color="#55A868", ax=ax)
    ax.set_title("Top 10 Produk Berdasarkan Pendapatan")
    ax.set_xlabel("Pendapatan (Rp)")
    ax.set_ylabel("")
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"Rp{x/1e6:.1f}jt"))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

with st.expander("Lihat 5 Produk dengan Penjualan Terendah"):
    bottom_5 = by_prod.nsmallest(5, ["total_terjual", "total_pendapatan"]).copy()
    bottom_5.columns = ["Nama Produk", "Total Terjual (pcs)", "Total Pendapatan (Rp)"]
    st.dataframe(bottom_5, use_container_width=True, hide_index=True)

st.divider()

# --- 2. TREN BULANAN & POLA HARI ---
st.subheader("2. Tren Bulanan & Pola Weekday vs Weekend")

df_view["bulan"] = df_view["tanggal_transaksi"].dt.to_period("M").astype(str)
df_view["hari_num"] = df_view["tanggal_transaksi"].dt.dayofweek
df_view["tipe_hari"] = df_view["hari_num"].isin([5, 6]).map({True: "Weekend", False: "Weekday"})

by_month = df_view.groupby("bulan", as_index=False)["jumlah_terjual"].sum()
by_date = df_view.groupby(["tanggal_transaksi", "hari_num", "tipe_hari"], as_index=False)["jumlah_terjual"].sum()

hari_label = {0: "Senin", 1: "Selasa", 2: "Rabu", 3: "Kamis", 4: "Jumat", 5: "Sabtu", 6: "Minggu"}
by_day = by_date.groupby("hari_num")["jumlah_terjual"].mean().reindex(range(7)).fillna(0).reset_index()
by_day["hari"] = by_day["hari_num"].map(hari_label)

col_l, col_r = st.columns(2)
with col_l:
    fig, ax = plt.subplots(figsize=(8, 4.5))
    sns.lineplot(data=by_month, x="bulan", y="jumlah_terjual", marker="o", linewidth=2.5, color="#4C72B0", ax=ax)
    ax.set_title("Tren Penjualan per Bulan")
    ax.set_xlabel("Bulan")
    ax.set_ylabel("Total Terjual (pcs)")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

with col_r:
    fig, ax = plt.subplots(figsize=(8, 4.5))
    sns.barplot(data=by_day, x="hari", y="jumlah_terjual", color="#DD8452", ax=ax)
    ax.set_title("Rata-rata Penjualan Harian per Hari")
    ax.set_xlabel("Hari")
    ax.set_ylabel("Rata-rata Terjual (pcs)")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

ww_avg = by_date.groupby("tipe_hari")["jumlah_terjual"].mean()
w1, w2 = st.columns(2)
w1.info(f"**Rata-rata Weekday (Senin–Jumat):** {ww_avg.get('Weekday', 0):.2f} pcs/hari")
w2.info(f"**Rata-rata Weekend (Sabtu–Minggu):** {ww_avg.get('Weekend', 0):.2f} pcs/hari")

st.divider()

# --- 3. ANALISIS SISA PRODUKSI (WASTE) ---
st.subheader("3. Analisis Sisa Produksi (Waste) Juni–Oktober 2026")
st.caption("Berdasarkan rekap waste bulanan keseluruhan periode Juni–Oktober 2026.")

if not waste_df.empty:
    waste_prod = waste_df.groupby("nama_produk", as_index=False)["total_waste"].sum().sort_values("total_waste", ascending=False)
    total_sales_all = sales_df.groupby("nama_produk", as_index=False)["jumlah_terjual"].sum()
    waste_rate = waste_prod.merge(total_sales_all, on="nama_produk", how="left")
    waste_rate["waste_rate_pct"] = (
        waste_rate["total_waste"] / (waste_rate["jumlah_terjual"] + waste_rate["total_waste"]) * 100
    ).round(2)

    col_l, col_r = st.columns(2)
    with col_l:
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.barplot(data=waste_prod, x="total_waste", y="nama_produk", color="#C44E52", ax=ax)
        ax.set_title("Total Waste per Produk")
        ax.set_xlabel("Total Waste (pcs)")
        ax.set_ylabel("")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    with col_r:
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.barplot(
            data=waste_rate.sort_values("waste_rate_pct", ascending=False),
            x="waste_rate_pct",
            y="nama_produk",
            color="#DD8452",
            ax=ax,
        )
        ax.set_title("Persentase Waste Rate per Produk")
        ax.set_xlabel("Waste Rate (%)")
        ax.set_ylabel("")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

st.divider()

# --- 4. VARIASI PERMINTAAN HARIAN ---
st.subheader("4. Variasi Permintaan Harian 4 Varian Utama")

core_strudel = [
    "Banana Strudel Choco Cheese",
    "Banana Strudel Choco",
    "Banana Strudel Cheese Nutella",
    "Banana Strudel Peanut Nutella",
]
df_core = df_view[df_view["nama_produk"].isin(core_strudel)]

if not df_core.empty:
    order_present = [p for p in core_strudel if p in df_core["nama_produk"].unique()]
    fig, ax = plt.subplots(figsize=(10, 4))
    sns.boxplot(data=df_core, x="jumlah_terjual", y="nama_produk", order=order_present, color="#4C72B0", ax=ax)
    ax.set_title("Sebaran Permintaan Harian Varian Utama Banana Strudel")
    ax.set_xlabel("Jumlah Terjual per Hari (pcs)")
    ax.set_ylabel("")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
    st.caption("Banana Cake Pcs tidak dimasukkan ke boxplot karena pola pesanan borongan (40–100 pcs pada 8 hari aktif).")
else:
    st.info("Tidak ada transaksi 4 varian utama pada filter yang dipilih.")

# --- VERIFIKASI CAKUPAN 3 PRODUK UTAMA (WEB APP FS / MODEL AE) ---
with st.expander("Ringkasan 3 Produk Utama Reguler (Verifikasi Web App SPK)"):
    reg = sales_df[sales_df["kategori_order"] == "Reguler"].copy()

    def group_product(name):
        low = str(name).lower()
        if "strudel" in low:
            return "Banana Strudel"
        if "nugget" in low:
            return "Banana Nugget"
        if "cake" in low and name != "Banana Cake Pcs":
            return "Banana Cake"
        return None

    reg["produk_utama"] = reg["nama_produk"].apply(group_product)
    summary_ae = (
        reg.dropna(subset=["produk_utama"])
        .groupby("produk_utama", as_index=False)
        .agg(
            total_terjual=("jumlah_terjual", "sum"),
            jumlah_tanggal=("tanggal_transaksi", "nunique"),
            total_pendapatan=("total_harga", "sum"),
        )
        .sort_values("total_terjual", ascending=False)
    )
    st.dataframe(summary_ae, use_container_width=True, hide_index=True)
    st.caption("Sesuai pemetaan model AE & dashboard web app: kategori Promo/Hampers dan Banana Cake Pcs dikecualikan.")