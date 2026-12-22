
import time
import streamlit as st

st.title("⏱️ เกมเติมศัพท์จับเวลา")

# 1. กำหนดเฉลย
correct_answers = [
    "apple",
    "ruler",
    "blueberry",
    "car",
    "cherry",
    "fish",
    "peach",
    "laptop",
    "lemon",
    "balloon"
]

# 2. กำหนดค่าเริ่มต้น
for i in range(1, 11):
    if f"ans{i}_val" not in st.session_state:
        st.session_state[f"ans{i}_val"] = ""

if "is_started" not in st.session_state:
    st.session_state.is_started = False

if "is_ended" not in st.session_state:
    st.session_state.is_ended = False


# 3. ฟังก์ชันเริ่มเกมใหม่
def reset_game():
    for i in range(1, 11):
        st.session_state[f"ans{i}_val"] = ""

    st.session_state.start = time.time()
    st.session_state.is_started = True
    st.session_state.is_ended = False


# 4. ฟังก์ชันแสดงผลคะแนน
@st.dialog("📊 สรุปผลการเล่นเกม")
def show_result_dialog():

    st.balloons()
    score = 0

    for i in range(1, 11):

        user_answer = st.session_state[f"ans{i}_val"].strip().lower()
        correct = correct_answers[i - 1]

        if user_answer == correct:
            st.success(f"✅ ข้อ {i}: ถูกต้อง")
            score += 1
        else:
            st.error(
                f"❌ ข้อ {i}: ยังไม่ถูกต้อง "
                f"(คุณตอบ '{user_answer}')"
            )
            st.write(f"เฉลย: {correct}")

    st.divider()

    st.info(f"🏆 ได้คะแนนรวม: {score}/10 คะแนน")

    if score >= 5:
        st.success("🎉 You win!")
    else:
        st.error("💀 You lose!")

    if st.button("🔄 เล่นอีกครั้ง"):
        reset_game()
        st.rerun()


# 5. ปุ่มเริ่มเกม
st.button("🎮 เริ่มเล่นเกม", on_click=reset_game)


# 6. แสดงเวลานับถอยหลัง
if st.session_state.is_started and not st.session_state.is_ended:

    time_left = int(90 - (time.time() - st.session_state.start))

    if time_left > 0:
        st.error(f"⏳ เหลือเวลา: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.rerun()


st.divider()


# 7. ช่องกรอกคำตอบ
questions = [
    "ข้อ 1: An `a _ _ l e` a day keeps the doctor away. 🍎",
    "ข้อ 2: I want buy `r _ l _ r`. 📏",
    "ข้อ 3: Mother love to eat `B _ _ e b e _ _ y`. 🫐",
    "ข้อ 4: Katy wasn't drive `C _ r`. 🚗",
    "ข้อ 5: sister like `C _ e _ _ y`. 🍒",
    "ข้อ 6: Cats love to eat `f _ s h`. 🐟",
    "ข้อ 7: mack like to `_ e _ c h`. 🍑",
    "ข้อ 8: I have to `L _ p _ o _`. 💻",
    "ข้อ 9: My name is `l _ m _ n`. 🍋",
    "ข้อ 10: jame don't like `B _ l _ _ n`. 🎈"
]

for i in range(1, 11):

    st.text_input(
        questions[i - 1],
        key=f"ans{i}_val",
        disabled=(
            not st.session_state.is_started
            or st.session_state.is_ended
        )
    )


# 8. ปุ่มส่งคำตอบ
if st.session_state.is_started and not st.session_state.is_ended:

    if st.button("📥 ส่งคำตอบ"):
        st.session_state.is_ended = True
        st.rerun()

    time.sleep(1)
    st.rerun()


# 9. แสดงหน้าต่างสรุปผล
if st.session_state.is_ended:
    show_result_dialog()


st.divider()

st.write("นางสาวณัฐชาตรี คงสุนทร เลขที่ 35 ม.4/5")
