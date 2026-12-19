# Interacting with Workflows

Source: /studio/workflows/interacting-with-workflows

> Send messages to running workflows, read their state, or update them, and build workflows that users interact with in a conversation.

These pages explain how external systems and users communicate with a workflow while it runs. Use signals, queries, and updates from code, or build conversational workflows that users drive from a chat interface.

### In this section

### Choose between signals, queries, and updates

The three mechanisms differ in how they communicate and what they can do:

| Feature | Communication Type | Modifies State | Returns Value | Can Execute Activities |
| ------- | ------------------ | -------------- | ------------- | ---------------------- |
| Signal  | Asynchronous       | Yes            | No            | No                     |
| Query   | Synchronous        | No             | Yes           | No                     |
| Update  | Synchronous        | Yes            | Yes           | Yes                    |

Use a signal to notify a workflow without waiting for an answer, a query to read its state, and an update when you need to change state and get a result back.
