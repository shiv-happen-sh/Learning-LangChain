#We can connect components into a chain, but many older chains were prebuilt for particular tasks. 
#Runnables provide a common interface for all components. Such as prompts, models, parsers, and retrievers so we can compose them more flexibly. 
#A composed sequence can then share methods such as invoke, batch, and stream, where supported.

import random
from abc import abstractmethod, ABC

#BEFORE RUNNABLES OR CHAINS

class FakeLLM:
    def __init__(self):
        print('LLM Created')

    def predict(self, prompt):

        response_list = [
            'Delhi is the capital of India.',
            'IPL is a cricket league.',
            'AI stands for Artificial Intelligence'
        ]
        return {'response': random.choice(response_list)}

class FakePromptTemplate:
    def __init__(self, template, input_variables):
        self.template = template
        self.input_variables = input_variables #The list which we didn't care about in newer versions of langchain

    def format(self, input_dict):
        return self.template.format(**input_dict)

llm = FakeLLM()

template = FakePromptTemplate(
    template='Write a {length} poem about {topic}.',
    input_variables=['length', 'topic']
)

prompt = template.format({'length': 'short', 'topic': 'India'})

result = llm.predict(prompt)
print(result)

#USING CHAINS - Here we don't use the format function or predict function, it's all done using the run function, the chain class provides an abstarction level hiding the format function and the predict function

class FakeLLMChain:
    def __init__(self, llm, prompt):
        self.llm = llm
        self.prompt = prompt

    def run(self, input_dict):
        final_prompt = self.prompt.format(input_dict)
        result = self.llm.predict(final_prompt)

        return result['response']

chain = FakeLLMChain(llm, template) #We use the same LLM and Prompt we used earlier i.e. using the same components present in langchain

result = chain.run({'length':'long', 'topic':'India'})

print(result)

#AFTER USING RUNNABLES - Here every component inherits the base class FakeRunnable with an abstract method invoke, thus this helps in standardising each component in the chain and can be now used in a better way

class FakeRunnable(ABC):
    @abstractmethod
    def invoke(self, input_data):
        pass

#The Modified Components:

class FakeLLMRunnable(FakeRunnable):
    def __init__(self):
        print('LLM Created')

    def invoke(self, prompt): #The standardized invoke method
        response_list = [
            'Delhi is the capital of India.',
            'IPL is a cricket league.',
            'AI stans for Artificial Intelligence'
        ]
        return {'response': random.choice(response_list)}

    def predict(self, prompt):
        response_list = [
            'Delhi is the capital of India.',
            'IPL is a cricket league.',
            'AI stands for Artificial Intelligence'
        ]
        return {'response': random.choice(response_list)}

class FakePromptTemplateRunnable(FakeRunnable):
    def __init__(self, template, input_variables):
        self.template = template
        self.input_variables = input_variables #The list which we didn't care about in newer versions of langchain

    def invoke(self, input_dict): #The standardized invoke method
        return self.template.format(**input_dict)

    def format(self, input_dict):
        return self.template.format(**input_dict)

class FakeStrOutputParserRunnable(FakeRunnable):
    def __init__(self):
        pass

    def invoke(self, input_data): #The standardized invoke method
        return input_data['response']

class FakeRunnableConnector(FakeRunnable):
    def __init__(self, runnable_list):
        self.runnable_list = runnable_list

    def invoke(self, input_data): #The standardized invoke method
        for runnable in self.runnable_list:
            input_data = runnable.invoke(input_data) #Forming a chain where output of the previous component acts as an input for the next component

        return input_data

parser = FakeStrOutputParserRunnable()

llm = FakeLLMRunnable()

template = FakePromptTemplateRunnable(
    template='Write a {length} poem about {topic}.',
    input_variables=['length', 'topic']
)

chainUsingRunnable = FakeRunnableConnector([template, llm, parser]) #The Runnables List, the order matters here as it decides whose output is whose input

result = chainUsingRunnable.invoke({'length':'long', 'topic':'India'})

print(result)

#We can also connect two runnables using each other by passing chain1 and chain2 ([chain1, chain2]) in the FakeRunnableConnector class.