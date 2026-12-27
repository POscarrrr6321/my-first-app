import time
import streamlit as st

st.title("เกมเติมคำภาษาอังกฤษกู้ระเบิด(ตัวหน้าพิมพ์ใหญ่)")

if "ans1_val" not in st.session_state:
    st.session_state.ans1_val = ""
if "ans2_val" not in st.session_state:
    st.session_state.ans2_val = ""
if "ans3_val" not in st.session_state:
    st.session_state.ans3_val = ""
if "ans4_val" not in st.session_state:
    st.session_state.ans4_val = ""
if "ans5_val" not in st.session_state:
    st.session_state.ans5_val = ""
if "ans6_val" not in st.session_state:
    st.session_state.ans6_val = ""
if "ans7_val" not in st.session_state:
    st.session_state.ans7_val = ""
if "ans8_val" not in st.session_state:
    st.session_state.ans8_val = ""
if "ans9_val" not in st.session_state:
    st.session_state.ans9_val = ""
if "ans10_val" not in st.session_state:
    st.session_state.ans10_val = ""

def reset_game():
    st.session_state.ans1_val = ""  
    st.session_state.ans2_val = "" 
    st.session_state.ans3_val = ""  
    st.session_state.ans4_val = ""  
    st.session_state.ans5_val = "" 
    st.session_state.ans6_val = ""  
    st.session_state.ans7_val = "" 
    st.session_state.ans8_val = ""  
    st.session_state.ans9_val = ""  
    st.session_state.ans10_val = ""  
    st.session_state.start = time.time()
    st.session_state.is_ended = False


@st.dialog("📊 สรุปผลการเล่นเกม")
def show_result_dialog(ans1, ans2, ans3, ans4, ans5, ans6, ans7, ans8, ans9, ans10):
    st.balloons()
    score = 0

    u_ans1 = ans1.strip().lower()
    u_ans2 = ans2.strip().lower()
    u_ans3 = ans3.strip().lower()
    u_ans4 = ans4.strip().lower()
    u_ans5 = ans5.strip().lower()
    u_ans6 = ans6.strip().lower()
    u_ans7 = ans7.strip().lower()
    u_ans8 = ans8.strip().lower()
    u_ans9 = ans9.strip().lower()
    u_ans10 = ans10.strip().lower()

    if u_ans1 == "Apple":
        st.success("✅ ข้อ 1: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 1: ยังไม่ถูกต้อง (คุณตอบ '{u_ans1}')")

    if u_ans2 == "Fish":
        st.success("✅ ข้อ 2: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 2: ยังไม่ถูกต้อง (คุณตอบ '{u_ans2}')")

    if u_ans3 == "Coconut":
        st.success("✅ ข้อ 3: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 3: ยังไม่ถูกต้อง (คุณตอบ '{u_ans3}')")

    if u_ans4 == "Pencil":
        st.success("✅ ข้อ 4: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 4: ยังไม่ถูกต้อง (คุณตอบ '{u_ans4}')")

    if u_ans5 == "Ruler":
        st.success("✅ ข้อ 5: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 5: ยังไม่ถูกต้อง (คุณตอบ '{u_ans5}')")

    if u_ans6 == "Banana":
        st.success("✅ ข้อ 6: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 6: ยังไม่ถูกต้อง (คุณตอบ '{u_ans6}')")

    if u_ans7 == "Backpack":
        st.success("✅ ข้อ 7: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 7: ยังไม่ถูกต้อง (คุณตอบ '{u_ans7}')")

    if u_ans8 == "Mango":
        st.success("✅ ข้อ 8: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 8: ยังไม่ถูกต้อง (คุณตอบ '{u_ans8}')")

    if u_ans9 == "Bulb":
        st.success("✅ ข้อ 9: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 9: ยังไม่ถูกต้อง (คุณตอบ '{u_ans9}')")

    if u_ans10 == "Glasses":
        st.success("✅ ข้อ 10: ถูกต้อง")
        score += 1
    else:
        st.error(f"❌ ข้อ 10: ยังไม่ถูกต้อง (คุณตอบ '{u_ans10}')")


    st.info(f"🏆 ได้คะแนนรวม: {score} คะแนน")

    if score >= 8:
        st.success("🎉 You win!")
    else:
        st.error("💀 You lose!")


st.button("🎮 เริ่มเล่นเกม", on_click=reset_game)

if "start" in st.session_state and not st.session_state.get("is_ended", False):
    time_left = int(35 - (time.time() - st.session_state.start))

    if time_left > 0:
        st.error(f"⏳ เหลือเวลา: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.error("💀 You lose!")
        st.rerun()

st.divider()


ans1 = st.text_input(
    "ข้อ 1: An `a _ _ l e` a day keeps the doctor away. ",
    value=st.session_state.ans1_val,
)
ans2 = st.text_input(
    "ข้อ 2: Cats love to eat `f _ s h`.",
    value=st.session_state.ans2_val,
)
ans3 = st.text_input(
    "ข้อ 3: C_c_n_t is a very hard fruit.",
    value=st.session_state.ans3_val,
)
ans4 = st.text_input(
    "ข้อ 4: you have to sharpen you P_n__l",
    value=st.session_state.ans4_val,
)

ans5 = st.text_input(
    "ข้อ 5: i need a R__er to draw a straight line",
    value=st.session_state.ans5_val,
)
ans6 = st.text_input(
    "ข้อ 6: people say monkeys eat B__an_",
    value=st.session_state.ans6_val,
)

ans7 = st.text_input(
    "ข้อ 7: don't forget to grab your B__kpa__ before going to school",
    value=st.session_state.ans7_val,
)
ans8 = st.text_input(
    "ข้อ 8: i love M__go",
    value=st.session_state.ans8_val,
)

ans9 = st.text_input(
    "ข้อ 9: you need a light B___b to see in the dark",
    value=st.session_state.ans9_val,
)
ans10 = st.text_input(
    "ข้อ 10: i can't see without G__ss_s",
    value=st.session_state.ans10_val,
)

st.session_state.ans1_val = ans1
st.session_state.ans2_val = ans2
st.session_state.ans3_val = ans3
st.session_state.ans4_val = ans4
st.session_state.ans5_val = ans5
st.session_state.ans6_val = ans6
st.session_state.ans7_val = ans7
st.session_state.ans8_val = ans8
st.session_state.ans9_val = ans9
st.session_state.ans10_val = ans10


if "start" in st.session_state and not st.session_state.get("is_ended", False):
    if st.button("📥 ส่งคำตอบ"):
        st.session_state.is_ended = True
        st.rerun()

    time.sleep(1)
    st.rerun()

if st.session_state.get("is_ended", False):
    show_result_dialog(ans1, ans2, ans3, ans4, ans5, ans6, ans7, ans8, ans9, ans10)

st.divider()
st.write("นายพงศ์เพียร ห่างสูงเนิน เลขที่ 22 ม.4/5")

