import spacy

def predict_skills(text):
    try:
        nlp = spacy.load("./custom_ner_model")
        doc = nlp(text)
        skills = [ent.text for ent in doc.ents if ent.label_ == "SKILL"]
        return skills
    except OSError:
        print("Custom model not found. Run train.py first.")
        return []

if __name__ == "__main__":
    sample_text = "I am a software engineer with strong knowledge of Python, React, and AWS."
    skills = predict_skills(sample_text)
    print("Extracted skills:", skills)
