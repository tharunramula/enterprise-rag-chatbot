function Sidebar() {
  return (
    <div className="sidebar">

      <h2>Chats</h2>

      <button className="new-chat">
        + New Chat
      </button>

      <div className="history">

        <div className="history-item">
          Meta Annual Report
        </div>

        <div className="history-item">
          Nvidia Annual Report
        </div>

      </div>

    </div>
  );
}

export default Sidebar;