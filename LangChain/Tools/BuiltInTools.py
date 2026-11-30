from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools import ShellTool

search_tool = DuckDuckGoSearchRun()

results = search_tool.invoke('Chess News') #Also a Runnable!

print(results)

shell_tool = ShellTool()

results = shell_tool.invoke('whoami') 

print(results)

#There are many other built-in tools in langchain, refer documentation