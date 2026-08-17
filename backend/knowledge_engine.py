import pandas as pd
import os
import re


# --------------------------------------------------
# Load Healthcare Knowledge Base
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(
    BASE_DIR,
    "..",
    "datasets",
    "healthcare",
    "health_facts.csv"
)


knowledge = pd.read_csv(DATA_PATH)


# --------------------------------------------------
# Normalize Text
# --------------------------------------------------

def normalize(text):

    text = str(text).lower()

    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)

    text = re.sub(r"\s+", " ", text)

    return text.strip()


# --------------------------------------------------
# Healthcare Answer
# --------------------------------------------------

def healthcare_answer(question):

    question_clean = normalize(question)

    best_match = None
    best_score = 0


    # ----------------------------------------------
    # Search diseases
    # ----------------------------------------------

    for _, row in knowledge.iterrows():

        disease = normalize(row["Disease"])

        disease_words = disease.split()

        score = 0

        for word in disease_words:

            if word in question_clean.split():

                score += 2


        # ------------------------------------------
        # Check symptoms
        # ------------------------------------------

        if "symptom" in question_clean:

            symptoms = normalize(row["Symptoms"])

            for word in symptoms.split():

                if word in question_clean.split():

                    score += 1


        # ------------------------------------------
        # Check treatment
        # ------------------------------------------

        if "treatment" in question_clean or \
           "medicine" in question_clean:

            treatment = normalize(row["Treatment"])

            for word in treatment.split():

                if word in question_clean.split():

                    score += 1


        if score > best_score:

            best_score = score

            best_match = row


    # ------------------------------------------------
    # No reliable match
    # ------------------------------------------------

    if best_match is None or best_score == 0:

        return {

            "answer":
            "I couldn't find this information in the healthcare knowledge base.",

            "source":
            "Healthcare Knowledge Base",

            "confidence":
            "0%"

        }


    # ------------------------------------------------
    # Build Answer
    # ------------------------------------------------

    answer = (

        f"Disease: {best_match['Disease']}\n"

        f"Symptoms: {best_match['Symptoms']}\n"

        f"Treatment: {best_match['Treatment']}"

    )


    # ------------------------------------------------
    # Confidence
    # ------------------------------------------------

    confidence = min(
        95,
        60 + (best_score * 5)
    )


    return {

        "answer": answer,

        "source":
        "Healthcare Knowledge Base",

        "confidence":
        f"{confidence}%"

    }