import streamlit as st
import time

st.set_page_config(
    page_title=" danger",
    page_icon=".....",
    layout="centered"
)


# Session
if "page" not in st.session_state:
    st.session_state.page = 1


# CSS
st.markdown("""
<style>

.main{
    background-color:#111;
}

.title{
    text-align:center;
    font-size:50px;
    color:#ff3366;
    font-weight:bold;
}

.msg{
    text-align:center;
    font-size:25px;
    padding:20px;
}

.stButton button{
    width:250px;
    height:55px;
    border-radius:30px;
    font-size:20px;
    background:#ff3366;
    color:white;
}

</style>
""", unsafe_allow_html=True)



# PAGE 1

if st.session_state.page == 1:


    st.markdown(
        '<div class="title"> Danger </div>',
        unsafe_allow_html=True
    )


    st.markdown("""
    <div class="msg">

    🔍 Scanning your  phone...

    <br><br>

    Secret information loading...

    😈

    </div>
    """,unsafe_allow_html=True)


    if st.button("Start Scan 🚀"):

        st.session_state.page=2
        st.rerun()



# PAGE 2

elif st.session_state.page == 2:


    st.title("⚠️ Warning ⚠️")


    with st.spinner("Finding secrets..."):

        time.sleep(2)


    st.write("""
     Analysis Complete!

    Detected:

    ✅ 99% Pagalpanti  
    ✅ 100% Drama  
    ✅ Unlimited Bakchodi Mode

    """)


    if st.button("Show Report 📄"):

        st.session_state.page=3
        st.rerun()



# PAGE 3


elif st.session_state.page == 3:


    st.title("🕵️ Secret Report")


    name=st.text_input(
        "Enter Friend Name "
    )


    if st.button("Generate Report"):


        if name:

            st.success(
                f"""
                Report of {name}

                🧠 Intelligence: 50%
                😂 Comedy Level: 200%
                😴 Laziness: Maximum

                """
            )


            st.session_state.page=4
            st.rerun()




# PAGE 4


elif st.session_state.page == 4:


    st.balloons()


    st.markdown(
    '<div class="title">🤣 GOTCHA 🤣</div>',
    unsafe_allow_html=True
    )


    st.markdown("""
    <div class="msg">

    😂 Don't worry!

    <br><br>

    No phone was hacked.

    <br>

    You were just pranked 😜

    <br><br>

    ❤️ Best Friend Forever ❤️

    </div>
    """,
    unsafe_allow_html=True)



    if st.button("Restart 🔄"):

        st.session_state.page=1
        st.rerun()