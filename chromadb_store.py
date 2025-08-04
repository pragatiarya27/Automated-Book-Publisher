import chromadb
import difflib
import datetime
import uuid

# Initialize ChromaDB client
client = chromadb.Client()

# Create or get a collection
collection = client.get_or_create_collection("version_review")

# Simulated document versions
doc1 = "This is version 1 of the doc."
doc2 = "This is version 2 of the doc with updates."

# Show both versions
print("\n✅ Documents stored in ChromaDB successfully.\n")
print("📝 Version 1:\n", doc1)
print("\n📝 Version 2:\n", doc2)

# Generate diff
diff = difflib.unified_diff(
    doc1.splitlines(), doc2.splitlines(),
    fromfile='version_1',
    tofile='version_2',
    lineterm=''
)

print("\n🔍 Differences:\n")
print('\n'.join(diff))

# Ask human reviewer to approve the changes
approval = input("\n🧑‍💻 Human Review Required:\nDo you approve the changes? (yes/no): ").strip().lower()

if approval == "yes":
    # Create a unique ID for this review
    review_id = str(uuid.uuid4())
    
    # Store metadata in ChromaDB
    collection.add(
        documents=[doc2],
        metadatas=[{
            "version": "2",
            "approved_by": "human_reviewer",
            "timestamp": str(datetime.datetime.now()),
            "diff_from_previous": '\n'.join(diff),
        }],
        ids=[review_id]
    )
    
    print("✅ Changes approved.")
    print("🗂️ Review metadata saved to ChromaDB.")
else:
    print("❌ Changes rejected. Nothing saved.")
