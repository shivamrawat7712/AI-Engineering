# LLM Fundamentals — Day 01

**Phase:** LLM Application Foundations  
**Topic:** Introduction to Large Language Models  
**Status:** Learning

## 1. What is an LLM?

A Large Language Model is a neural network trained on large amounts of data to understand and generate human-like language.

Examples: GPT, Claude, Gemini and Llama.

## 2. Important concepts

| Concept | Definition |
|---|---|
| Token | A unit of text processed by a model |
| Context Window | The amount of information a model can process in context |
| Inference | Using a trained model to generate predictions |
| Temperature | A parameter influencing generation variability |
| Prompt | Input instructions or information provided to a model |
| Hallucination | Generated information that is incorrect or unsupported |
| API | Interface allowing applications to communicate with external services |

## 3. Model execution flow

1. User provides input.
2. Input is tokenized.
3. Model processes the tokens and context.
4. Model generates output tokens.
5. Output is returned to the application.

## 4. Training vs Inference

**Training:** Learning model parameters from data.

**Inference:** Using the trained model to generate a response.

As an AI application engineer, my initial focus is inference and application integration.

## 5. How applications communicate with LLMs

1. Application collects user input.
2. Backend sends an API request.
3. Provider processes the request.
4. Model generates a response.
5. Backend receives and processes the response.
6. Application displays the result.

## 6. Important engineering considerations

- API key security
- Input and output token usage
- Context window limitations
- API latency
- Error handling
- Rate limits
- Model output reliability

## 7. Practical implementation

Built a basic TypeScript application using:

- Python
- Gemini SDK
- Responses API
- Environment variables

The application accepts a prompt and returns an LLM-generated response.

## 8. My understanding

An LLM provides the language-generation capability, while the backend application manages communication, data, validation and business logic.

An AI application combines these capabilities to solve a real-world problem.

## 9. Revision questions

1. What is an LLM?
2. What is inference?
3. How are tokens different from words?
4. What is a context window?
5. What is the difference between training and inference?
6. Why should API keys remain on the backend?
7. What happens when an application sends a request to an LLM?

