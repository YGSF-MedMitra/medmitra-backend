from rapidfuzz import process

medicine_names = [
    "Paracetamol",
    "Cetirizine",
    "Azithromycin",
    "Omeprazole"
]

def correct_typo(query):

    result = process.extractOne(query, medicine_names)

    return result