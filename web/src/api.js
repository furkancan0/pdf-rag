export async function api(path, options) {
  const r = await fetch(`/api${path}`, options);
  if (!r.ok) throw new Error((await r.json().catch(() => ({}))).detail || `Request failed (${r.status})`);
  return r.status === 204 ? null : r.json();
}

export async function streamChat(body, signal, onEvent) {
  const r = await fetch("/api/chat/stream", { method: "POST", signal,
    headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  if (!r.ok) throw new Error(`Request failed (${r.status})`);
  const reader = r.body.pipeThrough(new TextDecoderStream()).getReader();
  let buffer = "", finished = false;
  for (;;) {
    const { value, done } = await reader.read();
    if (done) break;
    const parts = (buffer + value).split("\n\n");
    buffer = parts.pop();
    for (const p of parts) {
      const event = JSON.parse(p.slice(6));
      finished ||= event.type === "done" || event.type === "error";
      onEvent(event);
    }
  }
  if (!finished) throw new Error("The connection closed before the answer finished");
}
