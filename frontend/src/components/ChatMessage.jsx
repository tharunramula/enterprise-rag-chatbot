function ChatMessage({ role, message, sources }) {

  return (
    <div className={role === "user" ? "user-message" : "ai-message"}>

      <strong>
        {role === "user" ? "You" : "AI"}
      </strong>

      <p>{message}</p>

      {
        role === "assistant" &&
        sources &&
        sources.length > 0 &&

        <div className="sources">

          <strong>Sources</strong>

          <ul>

            {sources.map((source, index) => (

              <li key={index}>
                {source}
              </li>

            ))}

          </ul>

        </div>

      }

    </div>
  );

}

export default ChatMessage;