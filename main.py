from dotenv import load_dotenv
load_dotenv()

from langchain_core import __version__ as core_version
# from langgraph import __version__ as lg_version
# from langchain_openai import ChatOpenAI
# from langchain_anthropic import ChatAnthropic
from langchain_groq import ChatGroq

print(f"langchain-core version:{core_version}")
# print(f"langgraph version:{lg_version}")

print()

def main():

    # print("Testing OpenAI")

    # llm = ChatOpenAI(model_name="gpt-4o-mini",temperature=0)
    # response = llm.invoke("Hi")
    # print(f"Response from ChatOpenAI:{response}")

    # print("Testing Anthropic")

    # llm_anthropic = ChatAnthropic(model = "claude-2",temperature=0)
    # response_anthtopic = llm_anthropic.invoke("Hi")
    # print(f"Response from ChatAnthropic:{response_anthropic}")

    print("Testing Groq")
    llm = ChatGroq(model_name="openai/gpt-oss-20b",temperature=0)
    response = llm.invoke("Hi")
    print(f"Response from ChatGroq:{response}")
    
    print("setup complete")
    
if __name__ == "__main__":
    main()
