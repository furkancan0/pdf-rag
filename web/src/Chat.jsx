import { useEffect, useRef, useState } from "react";
import DOMPurify from "dompurify";
import { api, streamChat } from "./api";

function Text({ text, sources, onSource }) {
  return <p>{text.split(/(\[S?\d+\]|\*\*[^*]+\*\*)/).map((part, i) => {
    const ref = part.match(/^\[S?(\d+)\]$/);
    const src = ref && sources[ref[1] - 1];
    if (src) return <button key={i} className="chip" onClick={() => onSource(src)}>S{ref[1]}</button>;
    return part.startsWith("**") ? <strong key={i}>{part.slice(2, -2)}</strong> : part;
  })}</p>;
}

const STEPS = ["Reading question", "Searching documents", "Writing answer"];

// Shows which step the server is on: finished steps get a check mark.
function Progress({ stage }) {
  const current = stage === "Sending" ? 0 : stage === "Searching documents" ? 1 : 2;
  return <ol className="steps">
    {STEPS.map((step, i) => <li key={step} className={i < current ? "done" : i === current ? "active" : ""}>
      {i < current ? "✓" : "○"} {step}
    </li>)}
  </ol>;
}

function CopyButton({ blocks }) {
  const [copied, setCopied] = useState(false);
  const copy = () => navigator.clipboard.writeText(blocks.filter(b => b.type === "text").map(b => b.text).join("\n\n"))
    .then(() => setCopied(true));
  return <button className="copy" onClick={copy}>{copied ? "Copied" : "Copy"}</button>;
}

export default function Chat({ initialId, documentId, onSource, onSaved, onFilter }) {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [live, setLive] = useState(null);
  const [zoom, setZoom] = useState(null);
  const id = useRef(initialId), abort = useRef(null), end = useRef(null);

  useEffect(() => {
    if (initialId) api(`/conversations/${initialId}`).then(c => { setMessages(c.messages); onFilter(c.document_id ?? ""); });
    return () => abort.current?.abort();
  }, []);
  useEffect(() => { end.current?.scrollIntoView({ block: "nearest" }); }, [messages, live]);
  useEffect(() => {
    const esc = e => e.key === "Escape" && setZoom(null);
    addEventListener("keydown", esc); return () => removeEventListener("keydown", esc);
  }, []);

  async function send(e) {
    e.preventDefault();
    const question = input.trim();
    if (!question || live) return;
    setInput("");
    setMessages(m => [...m, { role: "user", text: question }]);
    setLive({ stage: "Sending", text: "", sources: [] });
    abort.current = new AbortController();
    const fail = error => setMessages(m => [...m, { role: "assistant", error, sources: [] }]);
    try {
      await streamChat({ question, document_id: documentId, conversation_id: id.current }, abort.current.signal, ev => {
        if (ev.type === "stage") { id.current = ev.conversation_id; setLive(l => ({ ...l, stage: ev.stage })); }
        if (ev.type === "sources") setLive(l => ({ ...l, sources: ev.sources, stage: "Writing answer" }));
        if (ev.type === "token") setLive(l => ({ ...l, text: l.text + ev.text }));
        if (ev.type === "done") { setMessages(m => [...m, ev.message]); onSaved(id.current); }
        if (ev.type === "error") fail(ev.error);
      });
    } catch (err) {
      if (err.name !== "AbortError") fail(err.message);
    }
    setLive(null);
  }

  const block = (b, i, sources) => {
    if (b.type === "text") return <Text key={i} text={b.text} sources={sources} onSource={onSource} />;
    const src = sources[b.source.slice(1) - 1];
    return <figure key={i}>
      {b.type === "table"
        ? <div className="table" dangerouslySetInnerHTML={{ __html: DOMPurify.sanitize(b.html, { USE_PROFILES: { html: true }, FORBID_TAGS: ["style", "form", "img"], FORBID_ATTR: ["style"] }) }} />
        : <details open={b.open}>
            <summary>{b.label || "Related figure"}</summary>
            <button className="thumb" onClick={() => setZoom(b)}><img loading="lazy" src={`/api${b.url}`} alt={b.label || "Related figure"} /></button>
          </details>}
      <button className="chip" onClick={() => onSource(src)}>{b.source}</button>
    </figure>;
  };

  return (
    <>
      <div className="messages">
        {!messages.length && !live && <div className="bot">Hello! How can I help you today?</div>}
        {messages.map((m, i) => m.role === "user" ? <div key={i} className="user">{m.text}</div>
          : <div key={i} className="bot">{m.error ? <p className="error">{m.error}. Send the question again.</p>
              : <>
              {m.searched && <p className="muted">Searched for: {m.searched}</p>}
              {m.blocks.map((b, j) => block(b, j, m.sources))}
              <CopyButton blocks={m.blocks} />
            </>}</div>)}
        {live && <div className="bot" aria-live="polite">
          <Progress stage={live.stage} />
          {live.text && <Text text={live.text} sources={live.sources} onSource={onSource} />}
        </div>}
        <div ref={end} />
      </div>
      <form onSubmit={send}>
        <input value={input} onChange={e => setInput(e.target.value)} placeholder="Type your question here" aria-label="Question" />
        <button className="send" aria-label="Send" disabled={!!live || !input.trim()}>↑</button>
      </form>
      {zoom && <div className="lightbox" role="dialog" aria-label="Image" onClick={() => setZoom(null)}>
        <img src={`/api${zoom.url}`} alt={zoom.label || "Related figure"} /><p>{zoom.label}</p><button autoFocus>Close</button>
      </div>}
    </>
  );
}
