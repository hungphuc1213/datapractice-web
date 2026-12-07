// apps/web/src/components/profile/photo.ts
// Turns a picked image file into the upload the API accepts: centre-cropped square, 256 px, WebP (JPEG where the
// browser cannot encode WebP), well under the 512 KB server cap. Runs in the browser only.

export const AVATAR_PX = 256;
const MAX_INPUT_BYTES = 15 * 1024 * 1024;

export class PhotoError extends Error {}

function loadImage(file: File): Promise<HTMLImageElement> {
  return new Promise((resolve, reject) => {
    const url = URL.createObjectURL(file);
    const img = new Image();
    img.onload = () => {
      URL.revokeObjectURL(url);
      resolve(img);
    };
    img.onerror = () => {
      URL.revokeObjectURL(url);
      reject(new PhotoError("unreadable"));
    };
    img.src = url;
  });
}

/** Data URL of a centre-cropped 3:1 cover, 1500 x 500, WebP (JPEG fallback). Same errors as prepareAvatar. */
export async function prepareCover(file: File): Promise<string> {
  if (!/^image\/(jpeg|png|webp|gif|bmp|avif|heic|heif)$/.test(file.type)) throw new PhotoError("type");
  if (file.size > MAX_INPUT_BYTES) throw new PhotoError("size");
  const img = await loadImage(file);
  const W = 1500;
  const H = 500;
  const w = img.naturalWidth;
  const h = img.naturalHeight;
  if (!w || !h) throw new PhotoError("unreadable");
  // Largest 3:1 window in the middle of the picture.
  const cw = Math.min(w, h * 3);
  const ch = cw / 3;
  const canvas = document.createElement("canvas");
  canvas.width = W;
  canvas.height = H;
  const ctx = canvas.getContext("2d");
  if (!ctx) throw new PhotoError("unreadable");
  ctx.imageSmoothingQuality = "high";
  ctx.drawImage(img, (w - cw) / 2, (h - ch) / 2, cw, ch, 0, 0, W, H);
  const webp = canvas.toDataURL("image/webp", 0.82);
  return webp.startsWith("data:image/webp") ? webp : canvas.toDataURL("image/jpeg", 0.85);
}

/** Data URL of the cropped, resized photo. Throws PhotoError("type" | "size" | "unreadable"). */
export async function prepareAvatar(file: File): Promise<string> {
  if (!/^image\/(jpeg|png|webp|gif|bmp|avif|heic|heif)$/.test(file.type)) throw new PhotoError("type");
  if (file.size > MAX_INPUT_BYTES) throw new PhotoError("size");
  const img = await loadImage(file);
  const side = Math.min(img.naturalWidth, img.naturalHeight);
  if (!side) throw new PhotoError("unreadable");
  const canvas = document.createElement("canvas");
  canvas.width = AVATAR_PX;
  canvas.height = AVATAR_PX;
  const ctx = canvas.getContext("2d");
  if (!ctx) throw new PhotoError("unreadable");
  ctx.imageSmoothingQuality = "high";
  ctx.drawImage(img, (img.naturalWidth - side) / 2, (img.naturalHeight - side) / 2, side, side, 0, 0, AVATAR_PX, AVATAR_PX);
  const webp = canvas.toDataURL("image/webp", 0.86);
  return webp.startsWith("data:image/webp") ? webp : canvas.toDataURL("image/jpeg", 0.88);
}
