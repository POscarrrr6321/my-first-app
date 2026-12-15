import streamlit as st
st.title("🛒แอปพลิเคชั่นคำนวณราคาสินค้ารวม VAT 7%")

begPrice = st.number_input("กรอกราคาสินค้า (บาท):", min_value=0.0 , value=0.0)
disCent = st.number_input("กรอกส่วนลด(%):", min_value=0.0 , value=0.0)
disc = disCent/100 * begPrice
discPrice = begPrice - disc
vat = discPrice * 0.07
totPrice = discPrice + vat
st.header(f"• ส่วนลด: {disc:.2f} บาท")
st.header(f"• ราคาหลังลด: {discPrice:.2f} บาท")
st.header(f"• ภาษีมูลค่าเพิ่ม (VAT 7%): **{vat:.2f}** บาท")
st.header(f"• ราคาสุทธิ: {net_price:.2f} บาท")
st.divider()
st.write("นายพงศ์เพียร ห่างสูงเนิน เลขที่ 22  ม.4/5")
