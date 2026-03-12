
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import OPENAI_API_KEY, CHROMA_DB_PATH, INSUME_PATH

loader = PyPDFDirectoryLoader( INSUME_PATH )

documents = loader.load()

print( f"Se cargaron {len(documents)} documentos desde el directorio." )

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 5000,
    chunk_overlap = 1000,
)

docs_split = text_splitter.split_documents( documents )

print( f"Se crearon {len(docs_split)} chunks de texto.")

vectorstore = Chroma.from_documents(
    docs_split,
    embedding = OpenAIEmbeddings( model = "text-embedding-3-large" ),
    persist_directory = CHROMA_DB_PATH,

)

query = "¿Cuál es local que tiene una superficie de 125 metros cuadrados?"

results = vectorstore.similarity_search(
    query,
    k = 2
)

print( "Top 2 documentos más similares a la consulta:\n")
for i, doc in enumerate( results, start = 1):
    print( f"Contenido: {doc.page_content}" )
    print( f"Metadatos: {doc.metadata}" )