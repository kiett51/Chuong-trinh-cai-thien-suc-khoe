import streamlit as st

st.title('Chuong trinh cai thien suc khoe')

tab1, tab2, tab3, tab4 = st.tabs([
        'Luong nuoc can uong',
        'Buoc chan can di',
        'Kiem tra chi so BMI',
        'Kiem tra thoi gian ngu'])

with tab1:
    st.title('Khuyen nghi luong nuoc can uong moi ngay')
    tuoi = st.number_input('Nhap tuoi cua ban: ',min_value=1, max_value=100, value=18, step=1)
    if st.button('Kiem tra luong can uong'):
        if tuoi < 4:
            st.info('Khuyen nghi: 1,3 lit/ngay')
        elif 4 <= tuoi <= 8:
            st.info('Khuyen nghi: 1,7 lit/ngay')
        elif 9 <= tuoi <= 13:
            st.info('Khuyen nghi: 2,1 den 2,4 lit/ngay')
        elif 14 <= tuoi <= 18:
            st.info('Khuyen nghi: 2.3 den 3.3 lit/ngay')
        elif 19 <= tuoi <= 50:
            st.info('Khuyen nghi: 2,7 lit/ngay doi voi nu, 3,7 lit/ngay doi voi nam')
        elif tuoi > 50:
            st.info('Khuyen nghi: 2.5 den 3 lit/ngay (Tuy thuoc vao suc khoe)')
        else:
            st.warning('Vui long nhap do tuoi hop le')

with tab2:
    st.title('Khuyen nghi buoc chan can di moi ngay')
    tuoi = st.number_input('Nhap tuoi cua ban: ',min_value=5, max_value=100, value=18, step=1)
    if st.button('Kiem tra buoc chan can di'):
        if 5 <= tuoi <= 12:
            st.info('Khuyen nghi: 12.000 den 15.000 buoc/ngay')
        elif 13 <= tuoi <= 17:
            st.info('Khuyen nghi: 10.000 den 12.000 buoc/ngay')
        elif 18 <= tuoi <= 39:
            st.info('Khuyen nghi: 8.000 den 10.000 buoc/ngay')
        elif 40 <= tuoi <= 64:
            st.info('Khuyen nghi: 7.000 den 9.000 buoc/ngay')
        elif tuoi > 64:
            st.info('Khuyen nghi: 6.000 den 8.000 buoc/ngay')
        else:
            st.warning('Vui long nhap do tuoi hop le')

with tab3:
    st.title('Kiem tra chi so BMI cua ban')
    can_nang = st.number_input('Nhap can nang cua ban(kg): ',min_value=10.0, max_value=200.0, value = 60.0, step=0.1)
    chieu_cao = st.number_input('Nhap chieu cao cua ban(m): ',min_value=1.0, max_value=2.5, value=1.6, step=0.1)
    if st.button('Tinh chi so BMI'):
        bmi = can_nang / chieu_cao **2
        st.success(f'Chi so BMI cua ban la {bmi: 2f}')
        if bmi < 18.5:
            st.warning('Ban dang thieu can, nen an uong day du, ngu du gio(8h/ngay), an nhieu do an dinh duong hon!')
        elif 18.5 < bmi < 25:
            st.info('Ban co can nang binh thuong, hay duy tri loi song lanh manh!')
        elif 25 <= bmi < 30:
            st.warning('Ban dang thua can, nen can doi che do an uong va tap the duc!')
        else:
            st.error('Ban dang beo phi, nen gap chuyen gia dinh duong hoac bac si de tu van!')

with tab4:
    st.title('Kiem tra thoi gian ngu moi ngay')
    tabA, tabB = st.tabs(['Tre so sinh/Moi tap di', 'Tre nho/Nguoi lon'])
    with tabA:
        thang = st.number_input('Nhap so thang tuoi: ',min_value=0, max_value=12, value=1, step=1)
        if st.button('Tinh thoi gian can ngu theo thang tuoi'):
            if thang < 4:
                st.info('Can ngu 14 - 17 tieng moi ngay')
            else:
                st.info('Can ngu 12 - 15 tieng moi ngay')
    with tabB:
        tuoi = st.number_input('Nhap do tuoi cua ban: ',min_value=0, max_value=100, value=18, step=1)
        if st.button('Tinh thoi gian can ngu'):
            if tuoi < 3:
                st.info('Can ngu 11 - 14 tieng moi ngay')
            elif tuoi < 6:
                st.info('Can ngu 10 - 13 tieng moi ngay')
            elif tuoi < 14:
                st.info('Can ngu 9 - 11 tieng moi ngay')
            elif tuoi < 18:
                st.info('Can ngu 8 - 10 tieng moi ngay')
            elif tuoi < 65:
                st.info('Can ngu 7 - 9 tieng moi ngay')
            else:
                st.info('Can ngu 7 - 8 tieng moi ngay')