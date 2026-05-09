import chromadb


class ChromaDB:
    def __init__(self, path="./chroma_db", collection_name="resume"):
        self.client = chromadb.PersistentClient(path=path)
        self.collection_name = collection_name

        # create or get collection
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name
        )

    # ✅ FIXED: return self.collection (NOT db.get_collection)
    def get_collection(self):
        return self.collection

    def reset_collection(self):
        try:
            self.client.delete_collection(name=self.collection_name)
            print("🧹 Old collection deleted")
        except Exception:
            print("⚠️ No existing collection found")

        self.collection = self.client.get_or_create_collection(
            name=self.collection_name
        )
        return self.collection


# 🔥 Global instance
db = ChromaDB()

# ❌ REMOVE THIS (important)
# collection = db.get_collection()


# ✅ Use this function instead everywhere
def get_collection():
    return db.get_collection()
