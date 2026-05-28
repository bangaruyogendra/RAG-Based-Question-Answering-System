# reference:https://docs.trychroma.com/docs/




import chromadb
chromadb_client = chromadb.Client()

collection_name = "test_collection"

collection =  chromadb_client.get_or_create_collection(name=collection_name)

documents = [{
    "id":"doc1",
    "text":"This is the first document."
    },
    {
    "id":"doc2",
    "text":"This is the second document."
    },
    {
    "id":"doc3",
    "text":"This is the third document."
    }]

for doc in documents:
    collection.upsert(documents=[doc["text"]], ids=[doc["id"]])

query = "What is the first document about?"
results = collection.query(query_texts=[query], n_results=1)
print(results)

