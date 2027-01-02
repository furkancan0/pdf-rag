import { useCallback, useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import Chat from "./Chat";
import Documents from "./Documents";
import SourcePanel from "./SourcePanel";
import { api } from "./api";
import "./style.css";

function App() {
  const [tab, setTab] = useState("chat");
  const [docs, setDocs] = useState([]);
  const [history, setHistory] = useState([]);
  const [chat, setChat] = useState({ key: 0, id: null });
  const [filter, setFilter] = useState("");
  const [source, setSource] = useState(null);
  const [error, setError] = useState("");

  const refresh = useCallback(() => Promise.all([api("/documents"), api("/conversations")])
    .then(([d, h]) => { setDocs(d); setHistory(h); setError(""); }).catch(e => setError(e.message)), []);
  useEffect(() => { refresh(); const t = setInterval(refresh, 2000); return () => clearInterval(t); }, [refresh]);

  const open = id => { setChat(c => ({ key: c.key + 1, id })); setSource(null); setTab("chat"); };
  const remove = id => api(`/conversations/${id}`, { method: "DELETE" }).then(() => { if (id === chat.id) open(null); refresh(); });

  return (
    <div className={`app ${source && tab === "chat" ? "with-panel" : ""}`}>
      <nav>
        <h2>Menu</h2>
        <button className={tab === "chat" ? "on" : ""} onClick={() => setTab("chat")}>Chat</button>
        <button className={tab === "docs" ? "on" : ""} onClick={() => setTab("docs")}>Documents</button>
        <h2>Search in</h2>
        <label>
          <select aria-label="Search in" value={filter} onChange={e => setFilter(e.target.value)}>
            <option value="">All documents</option>
            {docs.filter(d => d.status === "indexed").map(d => <option key={d.id} value={d.id}>{d.filename}</option>)}
          </select>
        </label>
        <h2>Chat history</h2>
        <button className="new-chat" onClick={() => open(null)}>+ New chat</button>
        <div className="history">
          {!history.length && <p className="muted">No saved chats yet.</p>}
          {history.map(h => <div key={h.id} className="row">
            <button className={h.id === chat.id ? "on" : ""} onClick={() => { open(h.id); }}>{h.title}</button>
            <button aria-label={`Delete ${h.title}`} onClick={() => remove(h.id)}>×</button>
          </div>)}
        </div>
      </nav>
      <main>
        {error && <p className="error" role="alert">Can’t reach the server: {error}</p>}
        <div hidden={tab !== "chat"} className="fill">
          <Chat key={chat.key} initialId={chat.id} documentId={filter ? Number(filter) : null}
            onSource={setSource} onSaved={id => { setChat(c => ({ ...c, id })); refresh(); }} onFilter={setFilter} />
        </div>
        {tab === "docs" && <Documents docs={docs} refresh={refresh}
          onDeleted={id => { if (Number(filter) === id) setFilter(""); if (source?.document_id === id) setSource(null); }} />}
      </main>
      {source && tab === "chat" && <SourcePanel key={source.chunk_id} source={source} onClose={() => setSource(null)} />}
    </div>
  );
}
createRoot(document.getElementById("root")).render(<App />);
