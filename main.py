
import streamlit as st
from classes import Quiz

quiz = Quiz("data.txt")

st.title("Python Quiz")
st.header("Lists, dictionaries, functions and loops")

# Start quiz status
if "started" not in st.session_state:
    st.session_state.started = False


# STEP 1: Student Details
if st.session_state.started == False:

    st.subheader("Enter Your Details")

    name = st.text_input("Enter your name")

    show_review = st.checkbox(
        "Show correct answers after scoring"
    )

    if st.button("Start Quiz"):

        if name == "":
            st.warning("Please enter your name")

        else:
            st.session_state.started = True
            st.session_state.name = name
            st.session_state.show_review = show_review


# STEP 2: Display Quiz
if st.session_state.started == True:

    st.header("Welcome " + st.session_state.name)

    topics = quiz.get_topics()

    questions = []
    user_answers = []

    # Display topics and questions
    for topic in topics:

        if topic == "All":
            continue

        st.header(topic)

        topic_questions = quiz.get_questions(topic)

        for q in topic_questions:

            questions.append(q)

            answer = st.radio(
                q["text"],
                q["options"],
                index=None,
                key="question_" + str(len(questions))
            )

            user_answers.append(answer)


    # STEP 3: Check Score
    

if st.button("Check Score"):

    if None in user_answers:
        st.warning("Please answer all the questions")

    else:
        score = quiz.calculate_score(questions, user_answers)
        total = len(questions)
        percent = int(score / total * 100)

        st.header("Your Result")
        st.progress(percent)

        st.write(
            st.session_state.name
            + ", you scored "
            + str(score)
            + " out of "
            + str(total)
        )

        st.write("Percentage:", str(percent) + "%")

        # Pass or Fail
        if percent >= 75:
            st.success("Congratulations! You passed the quiz.")
            st.balloons()

        else:
            st.error("You failed! Your pass percentage is 75%.")
            st.warning("Please reattempt the quiz.")

        # Answer Review
        st.header("Answer Review")

        for i in range(len(questions)):

            st.subheader("Question " + str(i + 1))
            st.write(questions[i]["text"])

            if user_answers[i] == questions[i]["answer"]:
                st.success("Your Answer: " + user_answers[i])
                st.success("Correct Answer: " + questions[i]["answer"])

            else:
                st.error("Your Answer: " + user_answers[i])
                st.success("Correct Answer: " + questions[i]["answer"])

            # STEP 4: Display Result
            if percent >= 80:

                st.success("Excellent!")
                st.balloons()

            elif percent >= 50:

                st.success("Good job!")

            else:

                st.error("Try again! Keep practicing.")


            # STEP 5: Answer Review
            if st.session_state.show_review:

                st.header("Answer Review")

                for i in range(len(questions)):

                    if user_answers[i] == questions[i]["answer"]:

                        st.success(
                            questions[i]["text"] + " - Correct"
                        )

                    else:

                        st.error(
                            questions[i]["text"]
                            + " - Correct Answer: "
                            + questions[i]["answer"]
                        )
