from langchain_core.document import Document

from pathlib import Path
from langchain_comminity.document_loaders import CSVLoader, TextLoader, PyPDFLoader, WebBaseLoader,DirectoryLoader
import tempfile
import os
from bs4 import BeautifulSoup


with tempfile.NameTempFile(delete =False,suffix=".txt") as temp_file:
    temp_file.write(b"Hello, this is a test document.")
    temp_file_path = temp_file.name
    



def text_Loader(file_path:str)->Document:
    Loader = TextLoader(file_path)
    return Loader.load()

def directory_Loader(directory_path:str)->Document:
    try:
        with tempfile.TemporaryDirectory() as temp_dir:
            for i,doc in enumerate(range(5)):
                temp_file = Path(temp_dir) / f"document_{doc{i}}.txt"
                temp_file.write_text(f"This is a test doc{i}.")
    except Exception as e:
        print(f"Error creating temporary directory: {e}")
        return []   
    
    Loader = DirectoryLoader(temp_dir,glob="**/*.txt",loader_cls=TextLoader)
    documents=Loader.load()
    for doc in documents:
        print(f"Content: {doc.page_content}")
        print(f"Metadata: {doc.metadata}")
    os.remove(temp_dir)

def web_Loader(url:str)->Document:
    Loader = WebBaseLoader(url)
    return Loader.load()

def pdf_Loader(file_path:str)->Document:
    Loader = PyPDFLoader(file_path)
    return Loader.load()



if __name__ == "__main__":
    #text_docs = text_Loader(temp_file_path)
    #print(text_docs)
    #directory_Loader("path/to/directory")  
    #web_docs = web_Loader("https://www.example.com")
    #print(web_docs)  
    #pdf_docs = pdf_Loader("path/to/document.pdf")
    #print(pdf_docs)
    # Clean up the temporary file
    os.remove(temp_file_path)


