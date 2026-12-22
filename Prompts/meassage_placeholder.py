from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder

chat_template = ChatPromptTemplate([
    ('system','you are a helpful custmer support agent'),
    MessagesPlaceholder(variable_name = 'chat_history'),
    ('human','{query}')
])

chat_history = []
# Load Chat History
with open('chat_history.txt') as f:
    chat_history.extend(f.readlines())

print(chat_history)
#Create prompt
prompt =  chat_template = ({
    'chat_history':chat_history,
    'query':'where is my refund'
})