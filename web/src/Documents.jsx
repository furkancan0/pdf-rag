import { useState } from "react";
import { api } from "./api";

export default function Documents({ docs, refresh, onDeleted }) {
  const [confirming, setConfirming] = useState(null);
  const [over, setOver] = useState(false);
  const [error, setError] = useState("");

  async function upload(files) {
    setError("");
    for (const file of files) {
      const body = new FormData();
      body.append("file", file);
      await api("/documents", { method: "POST", body }).catch(e => setError(`${file.name}: ${e.message}`));
    }
    refresh();
  }
  const reindex = d => api(`/documents/${d.id}/reindex`, { method: "POST" }).then(refresh).catch(e => setError(e.message));

  const remove = d => { setConfirming(null); setError("");
    return api(`/documents/${d.id}`, { method: "DELETE" }).then(() => { onDeleted(d.id); refresh(); })
      .catch(e => setError(`${d.filename}: ${e.message}`)); };

  return (
    <section className="docs">
      <label className={`drop ${over ? "over" : ""}`} onDragOver={e => { e.preventDefault(); setOver(true); }}
        onDragLeave={() => setOver(false)} onDrop={e => { e.preventDefault(); setOver(false); upload(e.dataTransfer.files); }}>
        Drop PDFs here, or choose files
        <input type="file" accept="application/pdf" multiple onChange={e => { upload([...e.target.files]); e.target.value = ""; }} />
      </label>
      {error && <p className="error" role="alert">{error}</p>}
      {docs.map(d => <article key={d.id}>
        <header>
          <strong>{d.filename}</strong>
          {(d.status === "failed" || d.status === "indexed") &&
            <button onClick={() => reindex(d)}>{d.status === "failed" ? "Retry" : "Re-index"}</button>}
          {confirming === d.id
            ? <span><button onClick={() => remove(d)}>Confirm delete</button> <button onClick={() => setConfirming(null)}>Cancel</button></span>
            : <button onClick={() => setConfirming(d.id)}>Delete</button>}
        </header>
        {confirming === d.id && <p className="muted">Removes the file and its search index. Saved chats keep their answers and quoted passages.</p>}
        <progress max="100" value={d.progress} />
        <p className="muted">{d.status}, {d.stage} ({d.progress}%){d.attempts > 1 && `, attempt ${d.attempts}`}</p>
        {d.error && <p className="error">{d.error}</p>}
      </article>)}
    </section>
  );
}
