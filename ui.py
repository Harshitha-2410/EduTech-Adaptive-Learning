import streamlit as st
import requests
import google.generativeai as genai
genai.configure(api_key="AIzaSyBfcE7i--aX8md81g158XKzEcp1NUK_Sfw")
model=genai.GenerativeModel(model_name="gemini-2.0-flash")

st.title("EduTech Adaptive Learning")

selection=st.sidebar.selectbox("Choose the page",["Submit","Recommender","Feedback","chat tutor"])

if selection=="Submit":
    st.header("Submit learning form")
    with st.form("submit form"):
        id=st.number_input("Enter user id")
        topic=st.selectbox("Enter the topic",["Derivatives","Probability","Linear Equations","Limits",
                                              "Geometry","Statistics","Functions","Algebra","Calculus",
                                              "Trigonometry"])
        time=st.slider("Enter time spent",0,100)
        quiz=st.number_input("Enter quiz score")
        pref=st.selectbox("Enter preference",["Text","Audio","Visual","Interactive"])
        feed=st.text_area("Enter feedback")
        rating=st.slider("Enter rating",0,5)
        sub=st.form_submit_button("Submit")

        if sub:
            data={
                "user_id":id,
                "topic":topic,
                "time_spent":time,
                "quiz_score":quiz,
                "preference":pref,
                "feedback":feed,
                "rating":rating
            }
            res=requests.post("http://127.0.0.1:8000/submit",json=data)
            st.success(res.json()["message"])

elif(selection=="Feedback"):
    st.header("Feedback Sentiment Analysis")
    feedback=st.text_area("Feedback: ")
    if st.button("submit feedback"):
        res=requests.post("http://127.0.0.1:8000/feedback",json={"feedback":feedback})
        st.write(res.json()["Feedback"])

elif(selection=="chat tutor"):
    st.header("AI Tutor ChatBot")
    prmt=st.text_input("Ask Your Doubts : ")
    chat=model.start_chat(history=[])
    if st.button("Clear the Doubts"):
        res=chat.send_message(prmt)
        st.write("Tutor Response")
        st.write(res.text)

elif selection == "Recommender":
    st.header("Recommendation")
    userid = st.number_input("Enter the user id", min_value=1, step=1)
    if st.button("Recommend"):
        res = requests.get(f"http://127.0.0.1:8000/recommend/{userid}")
        response = res.json()
        st.write(response["Recommended"])
        st.session_state.recommendations = response.get("Recommended", [])

    if "recommendations" in st.session_state:
        topics = st.session_state.recommendations
        select_topic = st.selectbox("Select the recommended topic", topics)

        if st.button("Generate Questions"):
            prompt = f"Generate 5 practice questions for the topic: {select_topic}"
            response = model.generate_content(prompt)
            st.session_state.questions = response.text
            st.session_state.selected_topic = select_topic

    if "questions" in st.session_state:
        st.subheader(f"Generated Questions for {st.session_state.selected_topic}")
        st.write(st.session_state.questions)
