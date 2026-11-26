this is a data analysis project done by:
- Belkharroubi Younes
- Bensalem Noufel


very simple scripts that just fetches hotel data from 'agoda.com', a client side rendered website and in the future from 'booking.com' server side rendered


nearly same script is written in both javascript and python

* to run python script:
1 - install python
2 - cd into the root of the this repository "dataAnalysis/"
3 - type "python main.py" if it threw error try "py main.py" if not "pip main.py" if non worked check if you correctly installed python and have it's path set up


* to run javascript script:
1 - install node
2 - cd into "/dataAnalysis/javascript/" and run "npm install" (this will install needed libraries)
3 - cd back into "dataAnalysis/" (just "cd ..")
4 - type "node main"


if you neither worked, all i can say is SKILL ISSUE BOY, just ask any AI model and i'll probably help


LOCAL SLM INTEGRATION
=====================

This repository includes a bonus feature: a local Small Language Model (SLM) that allows you to ask natural language questions about the extracted hotel data from (PYproperties.csv).

It uses Ollama to run the model locally on your CPU, and LangChain to connect it to your CSV data using Retrieval-Augmented Generation (RAG). 


INSTALLATION:

1. INSTALL OLLAMA
Download and install Ollama for your operating system from: https://ollama.com/download
or run the command: "irm https://ollama.com/install.ps1 | iex"  
(Ensure Ollama is running in the background before proceeding, a lama icon should show in the taskbar).

2. DOWNLOAD THE REQUIRED MODELS
Open a terminal (PowerShell or Command Prompt) and run these two commands to download the language model and the embedding model:
   "ollama pull phi3:mini"
   "ollama pull nomic-embed-text"

3. SET UP THE PYTHON ENVIRONMENT (everything after this point is done inside results/ folder)
CD into the folder "results/" and run the following commands:

Create and activate a virtual environment:
   python -m venv venv

(If you are on Windows PowerShell and get a "scripts disabled" error, run this command first: "Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass")

Activate the environment:
run the command according to your system:
   Windows: ".\venv\Scripts\activate"
   Mac/Linux: "source venv/bin/activate"

Install the required Python libraries:
run the command:
   "pip install pandas langchain langchain-community langchain-ollama langchain-classic faiss-cpu"


USAGE
-----

Once the installation is complete and your virtual environment is active, start the assistant:
   python rag_hotel.py

NOTE ON FIRST RUN:
The very first time you run the script, it will take a few minutes at the "Creating embeddings..." step. This is normal. The script is reading your CSV file and doing math on your CPU to build a searchable database. Subsequent runs will start much faster.

Once loaded, you will see a "You:" prompt. Type your question (e.g., "What are the top 3 hotels in Algiers with the highest review score?") and press Enter. Type "exit" to quit.