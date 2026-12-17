// apps/web/src/lib/certificateExport.ts
// Download a certificate (components/certificates/CertificateArt) as a PNG image or a one-page A4 landscape PDF.
// Bug fixed 2026-12-17: "print → Save as PDF" produced a portrait page rotated 90°, so the saved certificate showed
// up sideways / upside down in many PDF viewers and on phones. Here the artwork is redrawn on a canvas at 2x and
// the PDF is written by hand with a landscape MediaBox (842 × 595 pt) and no /Rotate: it opens the right way up
// everywhere. No library: the SVG layer (frame, seal) is rasterised as an image, then every text run is drawn with
// the page's own (already loaded) fonts at the position the browser laid it out.

const W = 1123; // CertificateArt canvas (A4 at 96 dpi)
const H = 794;
const RES = 2; // output pixels per CSS pixel: 2246 × 1588

function loadImage(src: string): Promise<HTMLImageElement> {
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.onload = () => resolve(img);
    img.onerror = () => reject(new Error("certificate image"));
    img.src = src;
  });
}

/** Draw the certificate element (the 1123 × 794 `#certificate` node, possibly scaled on screen) on a canvas. */
export async function renderCertificate(node: HTMLElement): Promise<HTMLCanvasElement> {
  await document.fonts?.ready;
  const box = node.getBoundingClientRect();
  const s = box.width / W; // current on-screen scale of the artwork
  const canvas = document.createElement("canvas");
  canvas.width = W * RES;
  canvas.height = H * RES;
  const ctx = canvas.getContext("2d");
  if (!ctx) throw new Error("canvas");
  ctx.scale(RES, RES);
  ctx.fillStyle = getComputedStyle(node).backgroundColor || "#fffdf8";
  ctx.fillRect(0, 0, W, H);

  // 1. The SVG layer (frame, guilloche, seal): self-contained, gradients included.
  const svg = node.querySelector("svg");
  if (svg) {
    const clone = svg.cloneNode(true) as SVGSVGElement;
    clone.setAttribute("xmlns", "http://www.w3.org/2000/svg");
    clone.setAttribute("width", String(W));
    clone.setAttribute("height", String(H));
    const url = URL.createObjectURL(new Blob([new XMLSerializer().serializeToString(clone)], { type: "image/svg+xml" }));
    try {
      ctx.drawImage(await loadImage(url), 0, 0, W, H);
    } finally {
      URL.revokeObjectURL(url);
    }
  }

  // 2. Every text run, where the browser placed it.
  const walker = document.createTreeWalker(node, NodeFilter.SHOW_TEXT);
  for (let n = walker.nextNode(); n; n = walker.nextNode()) {
    const raw = n.textContent ?? "";
    if (!raw.trim() || n.parentElement?.closest("svg")) continue;
    const el = n.parentElement as HTMLElement;
    const st = getComputedStyle(el);
    const range = document.createRange();
    range.selectNodeContents(n);
    const r = range.getClientRects()[0];
    if (!r) continue;
    const text = st.textTransform === "uppercase" ? raw.toUpperCase() : raw;
    ctx.font = `${st.fontStyle} ${st.fontWeight} ${st.fontSize} ${st.fontFamily}`;
    const c = ctx as CanvasRenderingContext2D & { letterSpacing?: string };
    if ("letterSpacing" in c) c.letterSpacing = st.letterSpacing === "normal" ? "0px" : st.letterSpacing;
    ctx.fillStyle = st.color;
    ctx.textBaseline = "alphabetic";
    const m = ctx.measureText(text);
    const ascent = m.fontBoundingBoxAscent ?? parseFloat(st.fontSize) * 0.9;
    const descent = m.fontBoundingBoxDescent ?? parseFloat(st.fontSize) * 0.25;
    const top = (r.top - box.top) / s;
    const height = r.height / s;
    // The range box is the font's content area; centre the ascent + descent box in it.
    const baseline = top + (height - (ascent + descent)) / 2 + ascent;
    ctx.fillText(text, (r.left - box.left) / s, baseline);
  }
  return canvas;
}

function save(blob: Blob, filename: string) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 2000);
}

function toBlob(canvas: HTMLCanvasElement, type: string, quality?: number): Promise<Blob> {
  return new Promise((resolve, reject) => canvas.toBlob((b) => (b ? resolve(b) : reject(new Error("export"))), type, quality));
}

export async function downloadCertificatePng(node: HTMLElement, filename: string) {
  save(await toBlob(await renderCertificate(node), "image/png"), filename);
}

/** One A4 landscape page (842 × 595 pt) holding the certificate as a full-page JPEG. */
export async function downloadCertificatePdf(node: HTMLElement, filename: string) {
  const canvas = await renderCertificate(node);
  const jpeg = new Uint8Array(await (await toBlob(canvas, "image/jpeg", 0.95)).arrayBuffer());
  save(new Blob([buildPdf(jpeg, canvas.width, canvas.height)], { type: "application/pdf" }), filename);
}

function buildPdf(jpeg: Uint8Array, imgW: number, imgH: number): ArrayBuffer {
  const enc = new TextEncoder();
  const pageW = 842;
  const pageH = 595;
  const content = `q ${pageW} 0 0 ${pageH} 0 0 cm /Im0 Do Q`;
  const parts: Uint8Array[] = [];
  const offsets: number[] = [];
  let length = 0;
  const push = (p: Uint8Array | string) => {
    const b = typeof p === "string" ? enc.encode(p) : p;
    parts.push(b);
    length += b.length;
  };
  const obj = (n: number, body: string | (() => void)) => {
    offsets[n] = length;
    push(`${n} 0 obj\n`);
    if (typeof body === "string") push(body);
    else body();
    push("\nendobj\n");
  };
  push("%PDF-1.4\n%\xE2\xE3\xCF\xD3\n");
  obj(1, "<< /Type /Catalog /Pages 2 0 R >>");
  obj(2, "<< /Type /Pages /Kids [3 0 R] /Count 1 >>");
  obj(3, `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${pageW} ${pageH}] /Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R >>`);
  obj(4, () => {
    push(`<< /Type /XObject /Subtype /Image /Width ${imgW} /Height ${imgH} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${jpeg.length} >>\nstream\n`);
    push(jpeg);
    push("\nendstream");
  });
  obj(5, `<< /Length ${content.length} >>\nstream\n${content}\nendstream`);
  const xref = length;
  push(`xref\n0 6\n0000000000 65535 f \n`);
  for (let i = 1; i <= 5; i++) push(`${String(offsets[i]).padStart(10, "0")} 00000 n \n`);
  push(`trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n${xref}\n%%EOF\n`);
  const out = new Uint8Array(length);
  let at = 0;
  for (const p of parts) {
    out.set(p, at);
    at += p.length;
  }
  return out.buffer as ArrayBuffer;
}
