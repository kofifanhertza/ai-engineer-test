# Engineering Knowledge AI Agent Test

## Question 1
### Describe differences between REST API, MCP in the context of AI.
REST API is a stateless standarized architecture used by application can commmunicate with other application. REST are use as an interface for other application to access the AI service (e.g a backend system calling a computer vision service, or a front end applicationcalling a chatbot service.)

MCP is a standard that provide LLM ways to connect to external applications. MCP allows LLM to discover, understand, and use tool based on the context of the conversation making LLMs useful not only in answering questions, but also performing tasks.

## Question 2
### How REST API, MCP, can improve the AI use case.
While LLM can be used to answer questions, MCP provides AI with the tools to do something. MCP practically make AI agent can do much more task ranging from querying to database, performng web scraping, connected and performing action in external application, and more. REST API is how the AI agent can be called by other services. By exposing an AI service via a REST API, any other services can trigger the AI worflow using a simple HTTP request.

## Question 3
### How do you ensure that your AI agent answers correctly?
Ensuring the accuracy of the answer depends on the purpose of the AI agent. 

- For RAG/Knowledge agent, a set of testing must be done to the AI agent. This testing can be in a form of a set of questions and the answer from the AI agent then can be compared to the actual/ground truth of the knowledge using metrics such as context precision, recall or faithfulness 

- For Multi-agent system, a logging  must be setup to monitor what tools that the AI agent use when performing the task and the chain of thoughts of the agent when it's performing a task. The tool calling sequence and the chain of thoughts of the agent is then used to determine whether or not the AI agent perfomr the task correctly.

## Question 4
### Describe what can you do with Docker / Containerize environment in the context of AI
Docker and container are useful when shipping a AI application to eliminate any application dependency issue. When running a AI agent using a LLM model that in the server, Container also allow container orchestration platform such as Kubernetes to handle the scaling of the container based on the demand. 

## Question 5
### How do you finetune the LLM model from raw ?
First step of finetunng a model is gathering the data. The data then need to split to a training, test, and validation data. The next step is to determine whethere the LLM model need a full fine tuning (good for task that requires the LLM to perform task that are highly specialized and not require the knowledge base from the base model) or parameter efficient fine tuning which is freezing the base model and then adding information to the LLM. The next step is training the model itself and LLM models usually need a powerful hardware for fine tuning. The last step is evaluation to ensure that the LLM perfoms and generate answers as expected.