import streamlit as st

st.set_page_config(
    page_title="Aplikasi Perhitungan Laju Korosi",
    page_icon="📊",
    layout="centered"
)

def main():
    st.title("Aplikasi Perhitungan Laju Korosi")
    st.write("Aplikasi untuk menghitung laju korosi peralatan statis di Wilayah Kerja Rokan. Silahkan pilih nama peralatan pada menu di bawah ini.")

    tab1, tab2, tab3, = st.tabs(["Storage Tank", "Pressure Vessel", "Heat Exchanger"])
    
    with tab1:
        with st.form(key='ST_form'):

            st.header("Identifikasi Peralatan")
            st.info("Tentukan Area Operasional dan Jenis Peralatan")
            
            area_operasional = ['SLN', 'SLS', 'HO']
            area_operasional_terpilih = st.radio(
                label="Area Operasional:",
                options=area_operasional,
                index=0,
                horizontal=True,
                key="area"
                )

            jenis_peralatan = ['Shipping Tank', 'Wash Tank', 'Water Tank']
            jenis_peralatan_terpilih = st.selectbox(
                label="Jenis Peralatan:",
                options=jenis_peralatan,
                index=0,
                help="Jenis peralatan akan mempengaruhi kandungan fluida operasional."
                )
            
            st.markdown("---")

            st.header("Parameter Fluida")
            st.info("Tentukan Nilai-Nilai Parameter Fluida")
            
            suhu = st.number_input(
                "Suhu (°C)",
                min_value=0.0,
                max_value=300.0,
                value=50.0,
                step=1.0,
                format="%.1f")
            
            tekanan = st.number_input(
                "Tekanan (bar)",
                min_value=0.1,
                max_value=50.0,
                value=1.0,
                step=0.1,
                format="%.1f")
            
            submit_button = st.form_submit_button(label='Hitung Laju Korosi')
        
        if submit_button:
            try:
                jumlah = suhu + tekanan
                st.session_state.hasil = f"**{suhu} + {tekanan} = {jumlah}**"
            except Exception as e:
                st.session_state.hasil = f"Error: {e}"

    with tab2:
        st.success("Data berhasil ditampilkan!")
    
    with tab3:
        st.success("Data berhasil ditampilkan!")
        
if __name__ == "__main__":
    main()
