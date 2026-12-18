class Quiz:
    def __init__(self, filename):
        self.questions = []                       # list of dictionaries
        self.load(filename)

    def load(self, filename):
        letter_index = {"A": 0, "B": 1, "C": 2, "D": 3}
        for line in open(filename):
            line = line.strip()
            if line == "" or line.startswith("#"):
                continue
            parts = line.split("|")
            options = [parts[2], parts[3], parts[4], parts[5]]
            answer = options[letter_index[parts[6]]]
            question = {
                "topic": parts[0],
                "text": parts[1],
                "options": options,
                "answer": answer,
            }
            self.questions.append(question)

    def get_topics(self):
        topics = ["All"]
        for q in self.questions:
            if q["topic"] not in topics:
                topics.append(q["topic"])
        return topics

    def get_questions(self, topic):
        if topic == "All":
            return self.questions
        selected = []
        for q in self.questions:
            if q["topic"] == topic:
                selected.append(q)
        return selected

    def calculate_score(self, questions, user_answers):
        score = 0
        for i in range(len(questions)):
            if user_answers[i] == questions[i]["answer"]:
                score = score + 1
        return score