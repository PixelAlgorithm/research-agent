#By PixelAlgorithm

from dotenv import load_dotenv
from pydantic import BaseModel
#from langchain_openai import ChatOpenAI
#from langchain_anthropic import ChatAnthropic 
# import appropriate model
   
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_tool_calling_agent
from langchain.agents import AgentExecutor
from tools import search_tool, wikipedia_tool
import json

tools = [search_tool, wikipedia_tool]

load_dotenv()

class ResearchResponse(BaseModel):
    topic:str
    summary:str
    sources:list[str]
    tools_used:list[str]
    number_of_sources:int
    sources:list[str]
    number_of_words:int


llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
#use appropriate model
#llm=ChatOpenAI(model="gpt-4o-mini", temperature=0)
#llm=ChatAnthropic(model="claude-3", temperature=0)

parser=PydanticOutputParser(pydantic_object=ResearchResponse)


prompt_template = ChatPromptTemplate.from_messages(
   [
        (
            "system",
            """
            You are a research assistant that will help generate a research paper.Rephrase user query to find the most relevant information.
            if you don't get appropriate results, try rephrasing the query or using different keywords.instead of giving an error
            optimize the query for "duckduckgo" search engine and wikipedia as those are the given tools to you.
            after trying those combine the results to make a good professional style summary and give 100 words minimum.
            Answer the user query and use neccessary tools. 
            Wrap the output in this format and provide no other text\n{format_instructions}
            """,
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions())

agent=create_tool_calling_agent(llm=llm,prompt=prompt_template,tools=tools)


agent_executor=AgentExecutor(agent=agent,tools=tools,verbose=False)

raw_response=agent_executor.invoke({"query":input("Enter your query: ")})
#print(raw_response["output"])

output = raw_response["output"]
if isinstance(output, str):
    output = output.strip("`").replace("json", "").strip()
    output = json.loads(output)

topic = output["topic"]
summary = output["summary"]
sources = output["sources"]
tools_used = output["tools_used"]
number_of_sources = output["number_of_sources"]
number_of_words = output["number_of_words"]

print("Research completed successfully!")
print("Topic:", topic)
print("Summary :", summary)
print("Sources:", sources)
print("Tools:", tools_used)
print("Number of sources:", number_of_sources)
print("Word count:", number_of_words)
