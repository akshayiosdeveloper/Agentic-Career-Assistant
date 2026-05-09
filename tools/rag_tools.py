
from rag.retrieve import search_resume_tool
from utils.logger import log_input, log_tool
from rag.db import get_collection
from rag.embedding import get_embedding


def search_resume_tool(query):
    print("\n🔍 ===== RAG DEBUG START =====")

    # =====================================================
    # STEP 1: Receive query + embedding
    # =====================================================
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

    # =====================================================
    # STEP 3: Get collection
    # =====================================================
    try:
        print("\n📦 STEP 3: Getting collection...")
        collection = get_collection()
        print("✅ Collection loaded")
        print("📊 Collection count:", collection.count())

    except Exception as e:
        print("❌ ERROR getting collection:", e)
        return "Error accessing database"

    # =====================================================
    # STEP 4: Query vector DB
    # =====================================================
    try:
        print("\n🔍 STEP 4: Querying vector DB...")
        results = collection.query(
            query_embeddings=[embedding],
            n_results=12   # 🔥 increased for better coverage
        )
        print("✅ STEP 4 DONE: Query completed")

    except Exception as e:
        print("❌ ERROR during query:", e)
        return "Error querying database"

    # =====================================================
    # STEP 5: Process results (CRITICAL FIX AREA)
    # =====================================================
    try:
        print("\n📄 STEP 5: Processing results...")

        docs = results.get("documents", [])

        if not docs:
            print("⚠️ No documents found")
            return "No relevant data found."

        # 🔥 Flatten ALL groups
        all_chunks = []
        for group in docs:
            for doc in group:
                if doc and doc.strip():
                    all_chunks.append(doc.strip())

        if not all_chunks:
            print("⚠️ No valid chunks after cleaning")
            return "No relevant data found."

        # 🔥 Remove duplicates
        unique_chunks = list(dict.fromkeys(all_chunks))

        print("📦 Total raw chunks:", len(unique_chunks))

        # =====================================================
        # 🔥 STEP 5.1: Keyword-based reranking (IMPORTANT)
        # =====================================================

        priority_keywords = [
            "built",
            "worked on",
            "developed",
            "created",
            "system",
            "application",
            "chat",
            "video",
            "extraction",
            "analysis",
            "rag"
        ]

        def score_chunk(chunk):
            text = chunk.lower()
            return sum(1 for kw in priority_keywords if kw in text)

        # 🔥 Sort chunks by importance
        unique_chunks.sort(key=score_chunk, reverse=True)

        # =====================================================
        # 🔥 STEP 5.2: Filter job experience noise
        # =====================================================

        def is_valid_project(chunk):
            text = chunk.lower()

            # ❌ remove experience-heavy chunks
            if (
                "barclays" in text or
                "engineer" in text or
                "present" in text or
                "years" in text
            ):
                return False

            return True

        filtered_chunks = [c for c in unique_chunks if is_valid_project(c)]

        print("🧹 Filtered chunks:", len(filtered_chunks))

        # =====================================================
        # 🔥 STEP 5.3: Select top chunks
        # =====================================================

        top_chunks = filtered_chunks[:8]

        if not top_chunks:
            print("⚠️ No chunks after filtering")
            return "No relevant data found."

        # 🔥 Final context
        context = "\n\n---\n\n".join(top_chunks)

        print("✅ STEP 5 DONE: Context created")
        print("📄 Chunks used:", len(top_chunks))
        print("📄 Context length:", len(context))
        print("📄 Preview:\n", context[:300])

    except Exception as e:
        print("❌ ERROR processing results:", e)
        return "Error processing results"

    print("🔍 ===== RAG DEBUG END =====\n")

    # =====================================================
    # RETURN CONTEXT (IMPORTANT: NO LLM CALL HERE)
    # =====================================================
    return context
