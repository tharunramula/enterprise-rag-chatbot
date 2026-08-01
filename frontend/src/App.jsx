import { useState } from "react";
import axios from "axios";

import "./App.css";

import Header from "./components/Header";
import Sidebar from "./components/Sidebar";
import UploadBox from "./components/UploadBox";
import ChatInput from "./components/ChatInput";
import ChatMessage from "./components/ChatMessage";

function App() {
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      message:
        "👋 Welcome! Upload a PDF and ask me anything about the document.",
      sources: [],
    },
  ]);

  async function askQuestion(question) {
    // Add user message and temporary thinking message
    setMessages((prev) => [
      ...prev,
      {
        role: "user",
        message: question,
        sources: [],
      },
      {
        role: "assistant",
        message: "Thinking...",
        sources: [],
      },
    ]);

    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/chat",
        {
          question: question,
        }
      );

      setMessages((prev) => {
        const updated = [...prev];

        // Replace "Thinking..." with the actual response
        updated[updated.length - 1] = {
          role: "assistant",
          message: response.data.answer,
          sources: response.data.sources || [],
        };

        return updated;
      });
    } catch (error) {
      console.error(error);

      setMessages((prev) => {
        const updated = [...prev];

        updated[updated.length - 1] = {
          role: "assistant",
          message: "❌ Unable to contact the backend.",
          sources: [],
        };

        return updated;
      });
    }
  }

  return (
    <div className="app-container">
      <Sidebar />

      <div className="main">
        <Header />

        <UploadBox />

        <div className="chat-window">
          {messages.map((msg, index) => (
            <ChatMessage
              key={index}
              role={msg.role}
              message={msg.message}
              sources={msg.sources}
            />
          ))}
        </div>

        <ChatInput onSend={askQuestion} />
      </div>
    </div>
  );
}

export default App;