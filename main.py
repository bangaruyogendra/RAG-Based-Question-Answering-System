from dotenv import load_dotenv
load_dotenv()

from importlib.metadata import version
# from langchain_openai import ChatOpenAI
# from langchain_anthropic import ChatAnthropic
from langchain_groq import ChatGroq

# print(f"langchain-core version:{version("langchain-core")}")
# print(f"langgraph version:{version("langgraph")}")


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
