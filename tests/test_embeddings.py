
from app.embeddings.embedding_service import generate_embedding
from app.embeddings.similarity import cosine_similarity


sentences = [
    "ISRO developed PSLV.",
    "The Indian Space Research Organisation created the Polar Satellite Launch Vehicle.",
    "The weather in Chennai is very hot today."
]

vectors = []

for sentence in sentences:

    vector = generate_embedding(sentence)
    vectors.append(vector)

    print("\nSentence:", sentence)
    print("Vector dimensions:", len(vector))


print("\n========== COSINE SIMILARITY ==========")

similarity_ab = cosine_similarity(vectors[0], vectors[1])
similarity_ac = cosine_similarity(vectors[0], vectors[2])
similarity_bc = cosine_similarity(vectors[1], vectors[2])

print(f"Sentence A vs B: {similarity_ab:.4f}")
print(f"Sentence A vs C: {similarity_ac:.4f}")
print(f"Sentence B vs C: {similarity_bc:.4f}")
