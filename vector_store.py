import uuid
from functools import lru_cache

import chromadb
from sentence_transformers import SentenceTransformer

from rag.chunker import split_text


@lru_cache(maxsize=1)  # load the model only once
def get_model():
    return SentenceTransformer("all-MiniLM-L6-v2")


def retrieve(sources, questions, per_question=4):
    """Return sources containing only their most relevant passages."""
    documents, metadatas = [], []
    for source in sources:
        for chunk in split_text(source["content"]):
            documents.append(chunk)
            metadatas.append({"source_id": source["id"]})  # for citations
    if not documents:
        return []

    model = get_model()
    client = chromadb.EphemeralClient()  # temporary, kept in memory
    name = f"research-{uuid.uuid4().hex}"
    collection = client.create_collection(name, metadata={"hnsw:space": "cosine"})
    try:
        collection.add(
            ids=[str(i) for i in range(len(documents))],
            documents=documents,
            metadatas=metadatas,
            embeddings=model.encode(documents).tolist(),
        )
        found = collection.query(
            query_embeddings=model.encode(questions).tolist(),
            n_results=min(per_question, len(documents)),
        )
    finally:
        client.delete_collection(name)  # clean up

    chosen = {}  # a dictionary removes repeated pieces
    for ids, docs, metas in zip(found["ids"], found["documents"], found["metadatas"]):
        for chunk_id, text, meta in zip(ids, docs, metas):
            chosen[chunk_id] = (meta["source_id"], text)

    results = []
    for source in sources:
        passages = [text for sid, text in chosen.values() if sid == source["id"]]
        if passages:
            results.append({**source, "content": "\n...\n".join(passages)})
    return results


if __name__ == "__main__":
    samples = [
        {"id": "S1", "content": "Software helps doctors spot disease in X-ray images."},
        {"id": "S2", "content": "Bananas grow well in warm, wet weather."},
    ]
    print(retrieve(samples, ["How is AI used in diagnosis?"], per_question=1))