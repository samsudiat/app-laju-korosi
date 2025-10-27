import streamlit as st

st.set_page_config(
    page_title="Aplikasi Perhitungan Laju Korosi",
    page_icon="📊",
    layout="centered")

def main():
    st.title("Aplikasi Perhitungan Laju Korosi")
    st.write("Aplikasi untuk menghitung laju korosi peralatan statis. Pilihlah nama peralatan terlebih dahulu!")

    tab1, tab2, tab3, = st.tabs(["Storage Tank", "Pressure Vessel", "Heat Exchanger"])
    
    with tab1:
        
        st.subheader("Identifikasi Peralatan")
            
        area_operasional = ['HO', 'SLN', 'SLS']
        area_operasional_terpilih = st.radio(
            label="Area Operasional",
            options=area_operasional,
            index=0,
            horizontal=True,
            key="area-ST")

        jenis_peralatan = ['Clarifier Tank', 'Control Tank', 'Cooling Tank', 'Shipping Tank', 'Wash Tank', 'Water Tank']
        jenis_peralatan_terpilih = st.selectbox(
            label="Jenis Peralatan (contoh)",
            options=jenis_peralatan,
            index=0)
        
        st.subheader("Parameter Fluida (contoh)")
            
        A = st.number_input(
            "Tingkat Keasaman (pH)",
            min_value=0.0,
            value=7.0,
            step=0.1,
            format="%.1f",
            key="A-ST",
            help="Tingkat Keasaman atau pH fluida proses harus dalam rentang **0-14**")
            
        B = st.number_input(
            "Tekanan (P) [atm]",
            min_value=0.0,
            value=10.0,
            step=0.1,
            format="%.1f",
            key="B-ST",
            help="Tekanan fluida proses harus dalam satuan **atm**")
        
        def laju_korosi(A, B):
            if A <= 0 or B <= 0 :
                return 0, 0
    
            cr = (500 * A * 0.025) / (100 * B)
            return cr

        if st.button("Hitung Laju Korosi", key="button-ST", type="primary"):
            
            cr = laju_korosi(A, B)
            
            st.markdown("---")
            st.header("Hasil Perhitungan")

            if cr > 0:
                st.success(f"✅ Perhitungan Selesai!")
                st.metric(
                    label="Laju Korosi",
                    value=f"{cr:.4f} mmpy")        
                st.subheader("Detail Perhitungan")
                st.markdown(f"""
                - Area Operasional = **${area_operasional_terpilih}$**
                - Jenis Peralatan = **${jenis_peralatan_terpilih}$**
                - Tingkat Keasaman ($pH$) = **{A}**
                - Tekanan ($P$) = **{B} atm**""")
       
        else:
            st.error("❌ Kesalahan: Pastikan Tingkat Keasaman dan Tekanan > 0")
        
        st.markdown("---")
        st.info("""
        **Catatan Penting:**
        Perhitungan ini membutuhkan informasi area operasional dan jenis peralatan serta parameter tingkat keasaman dan tekanan fluida proses.""")
            
    with tab2:
        st.subheader("Identifikasi Peralatan")
            
        area_operasional = ['HO', 'SLN', 'SLS']
        area_operasional_terpilih = st.radio(
            label="Area Operasional",
            options=area_operasional,
            index=0,
            horizontal=True,
            key="area-PV")

        jenis_peralatan = ['Air Compressor', 'Air Cooler', 'Deaerator', 'Flare KO Drum', 'Gas Boot']
        jenis_peralatan_terpilih = st.selectbox(
            label="Jenis Peralatan (contoh)",
            options=jenis_peralatan,
            index=0)
        
        st.subheader("Parameter Fluida (contoh)")
            
        A = st.number_input(
            "Tingkat Keasaman (pH)",
            min_value=0.0,
            value=7.0,
            step=0.1,
            format="%.1f",
            key="A-PV",
            help="Tingkat Keasaman atau pH fluida proses harus dalam rentang **0-14**")
            
        B = st.number_input(
            "Tekanan (P) [atm]",
            min_value=0.0,
            value=10.0,
            step=0.1,
            format="%.1f",
            key="B-PV",
            help="Tekanan fluida proses harus dalam satuan **atm**")
        
        def laju_korosi(A, B):
            if A <= 0 or B <= 0 :
                return 0, 0
    
            cr = (500 * A * 0.025) / (100 * B)
            return cr

        if st.button("Hitung Laju Korosi", key="button-PV", type="primary"):
            
            cr = laju_korosi(A, B)
            
            st.markdown("---")
            st.header("Hasil Perhitungan")

            if cr > 0:
                st.success(f"✅ Perhitungan Selesai!")
                st.metric(
                    label="Laju Korosi",
                    value=f"{cr:.4f} mmpy")        
                st.subheader("Detail Perhitungan")
                st.markdown(f"""
                - Area Operasional = **${area_operasional_terpilih}$**
                - Jenis Peralatan = **${jenis_peralatan_terpilih}$**
                - Tingkat Keasaman ($pH$) = **{A}**
                - Tekanan ($P$) = **{B} atm**""")
       
        else:
            st.error("❌ Kesalahan: Pastikan Tingkat Keasaman dan Tekanan > 0")
        
        st.markdown("---")
        st.info("""
        **Catatan Penting:**
        Perhitungan ini membutuhkan informasi area operasional dan jenis peralatan serta parameter tingkat keasaman dan tekanan fluida proses.""")
    
    with tab3:
        st.subheader("Identifikasi Peralatan")
            
        area_operasional = ['HO', 'SLN', 'SLS']
        area_operasional_terpilih = st.radio(
            label="Area Operasional",
            options=area_operasional,
            index=0,
            horizontal=True,
            key="area-HX")

        jenis_peralatan = ['Gas Heat Exchanger', 'Glycol Heat Exchanger', 'Lube Oil Heat Exchanger']
        jenis_peralatan_terpilih = st.selectbox(
            label="Jenis Peralatan (contoh)",
            options=jenis_peralatan,
            index=0)
        
        st.subheader("Parameter Fluida (contoh)")
            
        A = st.number_input(
            "Tingkat Keasaman (pH)",
            min_value=0.0,
            value=7.0,
            step=0.1,
            format="%.1f",
            key="A-HX",
            help="Tingkat Keasaman atau pH fluida proses harus dalam rentang **0-14**")
            
        B = st.number_input(
            "Tekanan (P) [atm]",
            min_value=0.0,
            value=10.0,
            step=0.1,
            format="%.1f",
            key="B-HX",
            help="Tekanan fluida proses harus dalam satuan **atm**")
        
        def laju_korosi(A, B):
            if A <= 0 or B <= 0 :
                return 0, 0
    
            cr = (500 * A * 0.025) / (100 * B)
            return cr

        if st.button("Hitung Laju Korosi", key="button-HX", type="primary"):
            
            cr = laju_korosi(A, B)
            
            st.markdown("---")
            st.header("Hasil Perhitungan")

            if cr > 0:
                st.success(f"✅ Perhitungan Selesai!")
                st.metric(
                    label="Laju Korosi",
                    value=f"{cr:.4f} mmpy")        
                st.subheader("Detail Perhitungan")
                st.markdown(f"""
                - Area Operasional = **${area_operasional_terpilih}$**
                - Jenis Peralatan = **${jenis_peralatan_terpilih}$**
                - Tingkat Keasaman ($pH$) = **{A}**
                - Tekanan ($P$) = **{B} atm**""")
       
        else:
            st.error("❌ Kesalahan: Pastikan Tingkat Keasaman dan Tekanan > 0")
        
        st.markdown("---")
        st.info("""
        **Catatan Penting:**
        Perhitungan ini membutuhkan informasi area operasional dan jenis peralatan serta parameter tingkat keasaman dan tekanan fluida proses.""")
        
if __name__ == "__main__":
    main()
