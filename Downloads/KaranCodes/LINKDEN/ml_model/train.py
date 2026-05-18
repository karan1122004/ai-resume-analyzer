"""
This is a sample script for training or fine-tuning ML models for Resume Analysis.
In our current implementation, we use pre-trained spacy and sentence-transformer models.
This script can be used to fine-tune NER (Named Entity Recognition) models for better tech skill extraction.
"""
import spacy
from spacy.training.example import Example

def train_ner_model():
    print("Starting NER fine-tuning...")
    # Load base model
    nlp = spacy.blank("en")
    
    # Add NER pipeline
    if "ner" not in nlp.pipe_names:
        ner = nlp.add_pipe("ner")
    else:
        ner = nlp.get_pipe("ner")
        
    ner.add_label("SKILL")
    
    # Sample training data
    TRAIN_DATA = [
        ("I have 5 years of experience in Python and Java", {"entities": [(34, 40, "SKILL"), (45, 49, "SKILL")]}),
        ("Familiar with React and Node.js for frontend and backend", {"entities": [(14, 19, "SKILL"), (24, 31, "SKILL")]})
    ]
    
    # Train
    optimizer = nlp.begin_training()
    for i in range(10):
        losses = {}
        for text, annotations in TRAIN_DATA:
            doc = nlp.make_doc(text)
            example = Example.from_dict(doc, annotations)
            nlp.update([example], sgd=optimizer, losses=losses)
        print(f"Iteration {i}, Losses: {losses}")
        
    print("Training complete. Model saved to ./custom_ner_model")
    nlp.to_disk("./custom_ner_model")

if __name__ == "__main__":
    train_ner_model()
