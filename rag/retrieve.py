from rag.db import get_collection
from rag.embedding import get_embedding


def search_resume_tool(query):
    print("\n🔍 ===== RAG DEBUG START =====")

    try:
        print("📌 STEP 1: Received query:")
        print("➡️", query)

        print("\n📚 STEP 2: Generating embedding...")
        embedding = get_embedding(query)
        print("✅ STEP 2 DONE: Embedding generated")
        print("🔢 Embedding length:", len(embedding))

    except Exception as e:
        print("❌ ERROR in embedding:", e)
        return "Error generating embedding"

    try:
        print("\n📦 STEP 3: Getting collection...")
        collection = get_collection()
        print("✅ Collection loaded")

        print("📊 Collection count:", collection.count())

    except Exception as e:
        print("❌ ERROR getting collection:", e)
        return "Error accessing database"

    try:
        print("\n🔍 STEP 4: Querying vector DB...")
        results = collection.query(
            query_embeddings=[embedding],
            n_results=10   # 🔥 increased
        )
        print("✅ STEP 4 DONE: Query completed")

    except Exception as e:
        print("❌ ERROR during query:", e)
        return "Error querying database"

    try:
        print("\n📄 STEP 5: Processing results...")

        docs = results.get("documents", [])

        if not docs:
            print("⚠️ No documents found")
            return "No relevant data found."

        # =====================================================
        # 🔥 FIX: Flatten ALL chunks (not just docs[0])
        # =====================================================
        all_chunks = []

        for group in docs:
            for doc in group:
                if doc and doc.strip():
                    all_chunks.append(doc.strip())

        if not all_chunks:
            print("⚠️ No valid chunks")
            return "No relevant data found."

        # 🔥 Remove duplicates
        unique_chunks = list(dict.fromkeys(all_chunks))

        # 🔥 Merge into strong context
        context = "\n\n".join(unique_chunks)

        print("✅ STEP 5 DONE: Context created")
        print("📄 Total chunks used:", len(unique_chunks))
        print("📄 Context length:", len(context))
        print("📄 Preview:\n", context[:300])

    except Exception as e:
        print("❌ ERROR processing results:", e)
        return "Error processing results"

    print("🔍 ===== RAG DEBUG END =====\n")

    return context
