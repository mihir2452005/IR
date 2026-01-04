# -----------------------------------
# GENERIC BOOLEAN RETRIEVAL MODEL
# Using WHOOSH library
# -----------------------------------
from whoosh.fields import Schema, TEXT, ID
from whoosh.index import create_in
from whoosh.qparser import QueryParser
import os, shutil
# Step 1: Take number of documents from user
n = int(input("Enter number of documents: "))
documents = {}
# Step 2: Take documents as input from user
for i in range(1, n + 1):
    documents[str(i)] = input(f"Enter text for Document {i}: ")
# Step 3: Define schema
schema = Schema(doc_id=ID(stored=True), content=TEXT(stored=True))
# Step 4: Create index directory
if os.path.exists("index"):
    shutil.rmtree("index")
os.mkdir("index")
# Step 5: Create index and add documents
index = create_in("index", schema)
writer = index.writer()
for doc_id, text in documents.items():
    writer.add_document(doc_id=doc_id, content=text)
writer.commit()
# Step 6: Take Boolean query from user
print("\nUse Boolean operators: AND, OR, NOT")
print("Example: (data OR information) AND security NOT malware")
query_input = input("Enter Boolean query: ")
# Step 7: Perform Boolean search
with index.searcher() as searcher:
    parser = QueryParser("content", index.schema)
    query = parser.parse(query_input)
    results = searcher.search(query)
    print("\nMatching Documents:")
    if results:
        for r in results:
            print(f"Doc {r['doc_id']}: {r['content']}")
    else:
        print("No documents matched.")