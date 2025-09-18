import os
import asyncio
from langchain_community.document_loaders import AsyncHtmlLoader
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_community.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
from mains import llm, embeddings


# -----------------------------------------------------------------------------
# 1. Prepare knowledge base at startup
# -----------------------------------------------------------------------------

async def build_vectorstore(save_path="./faiss_index"):
    """Download Berlin WikiVoyage page and map into a FAISS vector store."""
    url = "https://en.wikivoyage.org/wiki/Berlin"
    loader = AsyncHtmlLoader(url)
    print("Downloading destination page ...")
    docs = await loader.aload()

    splitter = RecursiveCharacterTextSplitter(chunk_size=1024, chunk_overlap=128)  # Instance of the spliter
    chunks = sum([splitter.split_documents([d]) for d in docs], [])

    print(f"Embedding {len(chunks)} chunks ...")
    vectordb_client = FAISS.from_documents(chunks, embedding=embeddings)  # Generate the vector store

    vectordb_client.save_local(save_path)
    print(f"Vector store saved to {save_path}")



def get_travel_info_vectorstore():
        asyncio.run(build_vectorstore())

get_travel_info_vectorstore()

# ----------------------------------------------------------------------------
# 2. Define the Agent tools
# ----------------------------------------------------------------------------

