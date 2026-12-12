import streamlit as st
st.title ("cổng tiếp nhận cứu trợ gia đình cho dân nghèo")
if "so_lan_tu_choi" not in st.session_state :
    st.session_state.so_lan_tu_choi = 0 
if "da_dong_y" not in st.session_state :
    st.session_state.da_dong_y = False 
ho_ten = st.text_input("họ và tên nhà tài trợ :")
chuc_vu = st.text_input("chức vụ nhà tại trợ trong gia đình (mẹ,chị,bố) :")
so_tien = st.number_input("số tiền nhà tài trợ(VND)" , max_value=10000 , value=10000 , step=10000)
st.subheader(f"{chuc_vu} có đồng ý tài trợ cho con/em ko ?")
lan_tu_choi = st.session_state.so_lan_tu_choi
co_chu_nut_co = 18 + (lan_tu_choi * 14)
co_chu_nut_khong = max(8,18 - (lan_tu_choi * 4))
st.markdown(f"""
<style>
div[data-test="column"]:nth-of-type(2) button p {{font-size : {co_chu_nut_khong} px !imporitant;}}
</style>
""", unsafe_allow_html=True )
cot1, cot2 = st.columns([2,1])
with cot1 :
    if st.button("có đồng ý luôn" , type="primary" ,use_container_width=True) :
        st.session_state.da_dong_y = True 
with cot2 :
    if lan_tu_choi < 3 :
        if st.button ("không" , use_container_width=True) :
            st.session_state.so_lan_tu_choi +=1
            st.rerun()

if lan_tu_choi == 1 and not st.session_state.da_dong_y :
    st.warning("bấm nhầm rồi bấm lại nút có đi đại vương")
elif lan_tu_choi == 2 and not st.session_state.da_dong_y :
    st.warning("nút không sắp biến mất rồi bấm có đi")
elif lan_tu_choi >= 3 and not st.session_state.da_dong_y :
    st.error("nút không bị xóa rồi ấn có đi")

if st.session_state.da_dong_y :
    st.balloons()
    st.success(f"con/em xin cảm ơn {ho_ten} chức vụ {chuc_vu} đã quyên góp {so_tien:,} VND ***! ")
    ngan_hang = "BIDV"
    so_tai_khoan = "8829326872"
    noi_dung = f"{chuc_vu} {ho_ten} tai tro".replace(" ", "%20")
    link_qr = "https://" + f"img.vietqr.io/image/{ngan_hang}-{so_tai_khoan}-compact2.png?amount={so_tien}&addInfo={noi_dung}"
    st.image(link_qr, caption=f"Quét mã để chuyển {so_tien:,}đ cho Trung Anh", width=300)




