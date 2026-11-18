#Why didn't we continue using chains?
#Using chains was not an issue, but a chain is a very specific thing, it can be used only for a specific application
#Chains lack the concept of generalisation, and thus many chains have to be made for each type of usecase. This makes the codebase huge and maintaining it is a hefty job
#Many chains also imply more for the engineers to lean which is excatly the opposite of what chains were intended for (less work for engineers).
#That's why langchain devs though of introducing something more general and got an idea f Runnables
#The issue was that every component in langchain was not standardised, i.e. each component had it's own method and there was no common method that could be used to call them.
#Thus using runnables we did that, refer to fake_implementation_of_runnables.py
