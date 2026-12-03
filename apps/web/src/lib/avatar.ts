// apps/web/src/lib/avatar.ts
// Avatar colour from the name (rankings, Discuss, toasts): the same name always gets the same colour, so learners
// with the same initial no longer look identical. Colours keep white text readable (AA) in light and dark mode.
const AVATAR_BG = ["#7c5cbf", "#2f7d6d", "#c0583b", "#3a6fb0", "#a8487a", "#5b7a2e", "#b06a1f", "#1f7a8c", "#8a4fb5", "#b5475b"];

export function avatarColor(name: string): string {
  let h = 0;
  for (const ch of name) h = (h * 31 + ch.charCodeAt(0)) >>> 0;
  return AVATAR_BG[h % AVATAR_BG.length];
}

/** First letter of the public name ("Thảo N." -> "T"). */
export function avatarLetter(name: string): string {
  return name.trim().charAt(0).toUpperCase() || "?";
}
