# Conversation Management in LLM Applications

**Phase:** LLM Application Foundations  
**Day:** 02  
**Topic:** API communication and conversation history

## 1. API Request and Response

An API request is the information sent from an application to an external service.

An API response is the information returned by that service.

Important request components:
- Model identifier
- System instructions
- User input
- Generation configuration

## 2. Conversation History

LLMs do not automatically remember independent API requests.

Applications must provide relevant previous messages as context.

Conversation history generally contains:
- User messages
- Model responses
- Previous contextual information

## 3. Two approaches to conversation management

**Manual history management**

The application stores previous messages and sends relevant history with subsequent requests.

Advantages:
- Greater control over context.
- Custom history management.
- Easier to implement context filtering.

**SDK chat sessions**

The SDK maintains conversation history and handles subsequent messages.

Advantages:
- Less manual implementation.
- Convenient for conversational applications.
- Easier initial development.

## 4. System Instructions vs User Prompts

System instructions establish the assistant's behaviour and constraints.

User prompts contain the actual request from the user.

Example:

System: You are a Python tutor.

User: Explain Python loops.

## 5. Streaming vs Non-streaming

**Non-streaming:** The application receives the completed response.

**Streaming:** The application receives response chunks progressively.

Streaming improves perceived responsiveness in conversational applications.

## 6. Important distinction: Conversation Context vs Persistent Memory

Conversation context is the information available to the model during a particular conversation.

Persistent memory requires storing information beyond the lifetime of a session, usually in a database or another storage system.

## 7. Practical implementation

Implemented a conversational AI assistant using:
- Python
- Google Gen AI SDK
- Gemini API
- Chat sessions
- System instructions
- Python exception handling

## 8. My understanding

A conversational AI application needs to maintain relevant history and provide it to the model.

A chat session simplifies this process, but it does not automatically provide permanent memory across application restarts.

## 9. Revision questions

1. What is an API request?
2. What is the difference between a system instruction and user prompt?
3. Why do independent LLM API calls not automatically share context?
4. What is conversation history?
5. How does an SDK chat session work?
6. What is the difference between conversation context and persistent memory?
7. How does streaming differ from non-streaming?

