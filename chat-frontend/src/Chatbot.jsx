import { useState } from "react";
import "./App.css";

function Chatbot() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [isTyping, setIsTyping] = useState(false);

  const sendMessage = async () => {
    if (!input.trim()) return;

    setMessages((prev) => [...prev, { sender: "user", text: input }]);
    const userQuery = input;
    setInput("");
    setIsTyping(true);

    try {
      const response = await fetch("http://localhost:8000/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        credentials: "include",
        body: JSON.stringify({ chatinput: userQuery }),
      });

      const data = await response.json();
      let botReply = "";
      if (typeof data === "object") {
        botReply = data.output || data.body || data.reply || JSON.stringify(data);
      } else {
        botReply = data;
      }

      setMessages((prev) => [...prev, { sender: "bot", text: botReply }]);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        { sender: "bot", text: `⚠️ Error: Unable to reach server ${err}` },
      ]);
    } finally {
      setIsTyping(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === "Enter") sendMessage();
  };

  return (
    <div className="chatbot-container">
      <div className="header">Ask about Karthik</div>
      <div className="chatBox">
        {messages.map((msg, idx) => (
          <div
            key={idx}
            className={msg.sender === "user" ? "userMsg message" : "botMsg message"}
          >
            {msg.text}
          </div>
        ))}
        {isTyping && <div className="typing">Agent is typing...</div>}
      </div>
      <div className="inputContainer">
        <input
          className="input"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={handleKeyPress}
          placeholder="Type your message..."
        />
        <button className="button" onClick={sendMessage}>Send</button>
      </div>
    </div>
  );
}

export default Chatbot;
