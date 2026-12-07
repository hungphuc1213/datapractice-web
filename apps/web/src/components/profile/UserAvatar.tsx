// apps/web/src/components/profile/UserAvatar.tsx
// The signed-in user's avatar: their profile photo when they uploaded one, else initials on the brand gradient.
"use client";

import { useState } from "react";
import clsx from "clsx";
import { avatarSrc } from "@/lib/api/client";
import type { User } from "@/lib/api/models";
import { initials } from "@/lib/format";

export function UserAvatar({ user, className, textClassName }: { user: User; className?: string; textClassName?: string }) {
  const src = avatarSrc(user);
  const [broken, setBroken] = useState<string | null>(null);
  if (src && broken !== src) {
    return (
      // eslint-disable-next-line @next/next/no-img-element -- private, cookie-authenticated image: not for next/image
      <img src={src} alt="" onError={() => setBroken(src)} className={clsx("shrink-0 rounded-full object-cover", className)} />
    );
  }
  return (
    <span className={clsx("grid shrink-0 place-items-center rounded-full bg-brand-gradient-diag font-bold text-white", className, textClassName)}>
      {initials(user.full_name, user.email)}
    </span>
  );
}
