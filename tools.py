from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.tools import Tool
from datetime import datetime

# Use DuckDuckGoSearchRun directly - it's already a proper tool
search_tool = DuckDuckGoSearchRun()

# Add Wikipedia tool as well
wikipedia_tool = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())

tools = [search_tool, wikipedia_tool]


