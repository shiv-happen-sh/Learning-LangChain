#Used to create a placeholder for the chat_history itself
chat_history = [   
        ('assistant', 'The Bill will be passed in 2 months, you will have to wait till 2 months more unfortunately'), 
        ('assistant', 'You cannot know the info about the bill yet'),
        ('assistant', 'This delay is due to some stupid reason')
    ]
#Chat_history is usually stored in a database, for now assume this is our chat_history

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

#chat template
chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human', '{query}')
])

prompt = chat_template.invoke({'chat_history': chat_history, 'query': 'What is the reason??'})

print(prompt)
#This prompt can be sent to the LLM :) it has the previous chat_history as well