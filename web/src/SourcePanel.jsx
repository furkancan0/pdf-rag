import { useEffect, useRef, useState } from "react";
import * as pdfjs from "pdfjs-dist";
import worker from "pdfjs-dist/build/pdf.worker.min.mjs?url";
pdfjs.GlobalWorkerOptions.workerSrc = worker;

export default function SourcePanel({ source, onClose }) {
  const [pdf, setPdf] = useState(null);
  const [page, setPage] = useState(source.pages[0] || 1);
  const [scale, setScale] = useState(1.1);
  const [error, setError] = useState("");
  const canvas = useRef(null), mark = useRef(null);
  const boxes = source.boxes.filter(b => b.page === page);

  useEffect(() => {
    const task = pdfjs.getDocument(`/api/documents/${source.document_id}/file`);
    task.promise.then(setPdf).catch(e => setError(e.message));
    return () => { task.destroy(); };
  }, [source.document_id]);

  useEffect(() => {
    if (!pdf) return;
    let job, stale = false;
    pdf.getPage(page).then(p => {
      if (stale) return;
      const viewport = p.getViewport({ scale }), el = canvas.current, ratio = devicePixelRatio;
      el.width = viewport.width * ratio; el.height = viewport.height * ratio;
      el.style.width = `${viewport.width}px`; el.style.height = `${viewport.height}px`;
      job = p.render({ canvasContext: el.getContext("2d"), viewport, transform: [ratio, 0, 0, ratio, 0, 0] });
      job.promise.then(() => mark.current?.scrollIntoView({ block: "center" })).catch(() => {});
    });
    return () => { stale = true; job?.cancel(); };
  }, [pdf, page, scale]);

  return (
    <aside>
      <header>
        <strong>{source.document}</strong><button onClick={onClose}>Close</button>
      </header>
      <details>
        <summary>S{source.ref}, page {source.pages.join(", ")}{source.headings.length > 0 && `: ${source.headings.join(" / ")}`}</summary>
        <p>{source.text}</p>
      </details>
      <header>
        <button onClick={() => setScale(s => Math.max(0.5, s - 0.2))} aria-label="Zoom out">−</button>
        {Math.round(scale * 100)}%
        <button onClick={() => setScale(s => Math.min(3, s + 0.2))} aria-label="Zoom in">+</button>
        <span className="grow" />
        <button disabled={page <= 1} onClick={() => setPage(page - 1)} aria-label="Previous page">‹</button>
        {page} / {pdf?.numPages || "–"}
        <button disabled={!pdf || page >= pdf.numPages} onClick={() => setPage(page + 1)} aria-label="Next page">›</button>
      </header>
      {error && <p className="error">Could not open the PDF: {error}</p>}
      <div className="scroll">
        <div className="page">
          <canvas ref={canvas} />
          {boxes.map((b, i) => <div key={i} ref={i ? null : mark} className="mark" style={{
            left: `${b.x0 * 100}%`, top: `${b.y0 * 100}%`, width: `${(b.x1 - b.x0) * 100}%`, height: `${(b.y1 - b.y0) * 100}%` }} />)}
        </div>
      </div>
    </aside>
  );
}
