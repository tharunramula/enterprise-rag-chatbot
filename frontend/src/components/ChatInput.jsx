import { useState } from "react";

function ChatInput({ onSend }) {

  const [text, setText] = useState("");

  function send() {

    if (!text.trim()) return;

    onSend(text);

    setText("");

  }

  return (

    <div className="chat-input">

      <textarea

        rows="3"

        placeholder="Ask a question..."

        value={text}

        onChange={(e) => setText(e.target.value)}

      />

      <button onClick={send}>

        Send

      </button>

    </div>

  );

}

export default ChatInput;