"""Draw the stickers and animated GIF-style pictures of the comment box, and write their two lists:

    apps/web/public/comment-media/{sticker,gif}/<id>.svg
    apps/web/src/components/comments/media.json      (picker: id, label, search words)
    apps/api/app/media_ids.py                        (the ids the API accepts)

All artwork is drawn here (a database drum, a cat, a robot, a duck, a milk tea, a NULL ghost, word art, charts): no third-party pictures, no licence to track.
Never remove an id that is live: old comments point to it.      python scripts/authoring/gen_comment_media.py
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "apps/web/public/comment-media"
INK = "#3b1d35"

EYES = {
    "dot": '<g class="blink"><ellipse cx="98" cy="118" rx="7" ry="9"/><ellipse cx="142" cy="118" rx="7" ry="9"/></g><circle cx="100.500" cy="114.500" r="2.600" fill="#fff"/><circle cx="144.500" cy="114.500" r="2.600" fill="#fff"/>',
    "happy": '<path d="M88 121q10-13 20 0M132 121q10-13 20 0" class="ln"/>',
    "closed": '<path d="M88 117q10 9 20 0M132 117q10 9 20 0" class="ln"/>',
    "wide": '<circle cx="98" cy="116" r="13" fill="#fff" stroke="#3b1d35" stroke-width="4"/><circle cx="142" cy="116" r="13" fill="#fff" stroke="#3b1d35" stroke-width="4"/><circle cx="98" cy="116" r="5"/><circle cx="142" cy="116" r="5"/>',
    "x": '<path d="M90 109l16 16M106 109l-16 16M134 109l16 16M150 109l-16 16" class="ln"/>',
    "wink": '<ellipse cx="98" cy="118" rx="7" ry="9"/><circle cx="100.500" cy="114.500" r="2.600" fill="#fff"/><path d="M132 119q10-10 20 0" class="ln"/>',
    "heart": '<g class="beat" fill="#ff4d6d"><path d="M98 130c-22-14-13-29-4-27q3 1 4 5q1-4 4-5c9-2 18 13-4 27z"/><path d="M142 130c-22-14-13-29-4-27q3 1 4 5q1-4 4-5c9-2 18 13-4 27z"/></g>',
    "star": '<g class="twinkle" fill="#ffd166" stroke="#3b1d35" stroke-width="2.500" stroke-linejoin="round"><path d="M98 102l4.500 9.500 10.500 1.300-7.700 7.200 2 10.300-9.300-5-9.300 5 2-10.300-7.700-7.200 10.500-1.300z"/><path d="M142 102l4.500 9.500 10.500 1.300-7.700 7.200 2 10.300-9.300-5-9.300 5 2-10.300-7.700-7.200 10.500-1.300z"/></g>',
    "up": '<circle cx="98" cy="116" r="12" fill="#fff" stroke="#3b1d35" stroke-width="4"/><circle cx="142" cy="116" r="12" fill="#fff" stroke="#3b1d35" stroke-width="4"/><circle class="look" cx="101" cy="111" r="5"/><circle class="look" cx="145" cy="111" r="5"/>',
    "cool": '<path d="M78 108h84v8q0 16-18 16t-20-16h-8q-2 16-20 16t-18-16z"/><path d="M86 113h12M132 113h12" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".8"/>',
    "angry": '<path d="M86 103l20 9M154 103l-20 9" class="ln"/><ellipse cx="98" cy="121" rx="6" ry="8"/><ellipse cx="142" cy="121" rx="6" ry="8"/>',
}
MOUTHS = {
    "smile": '<path d="M108 138q12 12 24 0" class="ln"/>',
    "open": '<path d="M104 134h32q-1 21-16 21t-16-21z"/><path d="M110 149q10-8 20 0q-4 6-10 6t-10-6z" fill="#ff7d95"/>',
    "sad": '<path d="M107 148q13-13 26 0" class="ln"/>',
    "o": '<ellipse class="talk" cx="120" cy="144" rx="7" ry="9"/>',
    "flat": '<path d="M109 142h22" class="ln"/>',
    "wavy": '<path d="M102 143q6-8 12 0t12 0 12 0" class="ln"/>',
    "cry": '<path d="M103 152q1-18 17-18t17 18z"/><path d="M110 151q10-9 20 0z" fill="#ff7d95"/>',
}
ARM = 'fill="none" stroke="#7e3e70" stroke-width="13" stroke-linecap="round"'
ARMS = {
    "down": f'<path {ARM} d="M62 138q-18 8-18 26"/><path {ARM} d="M178 138q18 8 18 26"/>',
    "up": f'<g class="armL"><path {ARM} d="M62 128q-22-10-24-38"/></g><g class="armR"><path {ARM} d="M178 128q22-10 24-38"/></g>',
    "wave": f'<path {ARM} d="M62 138q-18 8-18 26"/><g class="armR"><path {ARM} d="M178 130q22-8 26-40"/></g>',
    "hips": f'<path {ARM} d="M62 128q-24 12-2 34"/><path {ARM} d="M178 128q24 12 2 34"/>',
    "hold": f'<path {ARM} d="M60 140q-4 28 34 30"/><path {ARM} d="M180 140q4 28-34 30"/>',
    "think": f'<path {ARM} d="M62 138q-18 8-18 26"/><path {ARM} d="M180 146q8 30-34 16"/>',
}
HEART = '<path d="M0 16c-30-19-18-40-6-37q5 1 6 7q1-6 6-7c12-3 24 18-6 37z"/>'
PROPS = {
    "none": "",
    "hearts": f'<g fill="#ff4d6d"><g transform="translate(40 74)"><g class="floatA">{HEART}</g></g><g transform="translate(204 58) scale(.75)"><g class="floatB">{HEART}</g></g></g>',
    "bigheart": f'<g transform="translate(120 170) scale(1.500)" fill="#ff4d6d" stroke="{INK}" stroke-width="2.500"><g class="beat">{HEART}</g></g>',
    "check": '<g class="pop"><circle cx="188" cy="66" r="27" fill="#22b573" stroke="#3b1d35" stroke-width="4"/><path d="M175 66l9 10 17-19" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>',
    "cross": '<g><circle cx="188" cy="66" r="27" fill="#e5484d" stroke="#3b1d35" stroke-width="4"/><path d="M178 56l20 20M198 56l-20 20" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>',
    "question": '<g fill="#f5a524" stroke="#3b1d35" stroke-width="2.500" font-family="Segoe UI,Roboto,Helvetica,Arial,sans-serif" font-weight="900"><text class="floatA" x="186" y="66" font-size="58">?</text><text class="floatB" x="32" y="72" font-size="42">?</text></g>',
    "bulb": '<g class="glow"><path d="M188 28a25 25 0 0 1 14 46v10h-28v-10a25 25 0 0 1 14-46z" fill="#ffd84d" stroke="#3b1d35" stroke-width="4"/><path d="M176 91h24" stroke="#3b1d35" stroke-width="6" stroke-linecap="round"/><path d="M150 40l-10-6M188 18V8M226 40l9-6" stroke="#f5a524" stroke-width="6" stroke-linecap="round"/></g>',
    "coffee": '<g><path class="floatB" d="M112 140q-7-8 0-15M128 140q-7-8 0-15" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".9"/><path d="M94 148h50v24q0 16-16 16h-18q-16 0-16-16z" fill="#fff" stroke="#3b1d35" stroke-width="4"/><path d="M144 154q18 0 16 13t-18 10" fill="none" stroke="#3b1d35" stroke-width="5"/><path d="M96 154h46" stroke="#8a5a3b" stroke-width="7"/></g>',
    "laptop": '<g><path d="M74 146h92l8 46H66z" fill="#cfd6e4" stroke="#3b1d35" stroke-width="4" stroke-linejoin="round"/><text x="120" y="178" text-anchor="middle" font-family="Consolas,Menlo,monospace" font-size="21" font-weight="700" fill="#3b1d35">SQL</text></g>',
    "bug": '<g class="crawl"><g transform="translate(190 66)"><path d="M-22-10l-10-7M-23 3h-12M-20 14l-10 8M22-10l10-7M23 3h12M20 14l10 8M-7-22l-6-10M7-22l6-10" stroke="#3b1d35" stroke-width="5" stroke-linecap="round"/><ellipse rx="22" ry="25" fill="#e5484d" stroke="#3b1d35" stroke-width="4"/><path d="M0-24V24" stroke="#3b1d35" stroke-width="4"/><circle cx="-10" cy="-3" r="4"/><circle cx="10" cy="-3" r="4"/><circle cx="-9" cy="11" r="3.500"/><circle cx="9" cy="11" r="3.500"/></g></g>',
    "zzz": '<g fill="#5b8def" stroke="#3b1d35" stroke-width="2" font-family="Segoe UI,Roboto,Helvetica,Arial,sans-serif" font-weight="900"><text class="z1" x="172" y="70" font-size="30">Z</text><text class="z2" x="194" y="48" font-size="38">Z</text></g>',
    "tears": '<g fill="#5bb8f5" stroke="#3b1d35" stroke-width="2.500"><path class="tearA" d="M88 128q-11 15 0 20q11-5 0-20z"/><path class="tearB" d="M152 128q-11 15 0 20q11-5 0-20z"/></g>',
    "sweat": '<path class="tearA" d="M166 76q-13 18 0 24q13-6 0-24z" fill="#5bb8f5" stroke="#3b1d35" stroke-width="3"/>',
    "trophy": '<g transform="translate(120 162)"><path d="M-26-20q-18 0-12 14t18 10M26-20q18 0 12 14t-18 10" fill="none" stroke="#3b1d35" stroke-width="5"/><path d="M-26-26h52q0 38-26 42q-26-4-26-42z" fill="#ffcb3d" stroke="#3b1d35" stroke-width="4"/><path d="M0 16v9M-16 28h32" stroke="#3b1d35" stroke-width="7" stroke-linecap="round"/><text y="3" text-anchor="middle" font-family="Segoe UI,Roboto,Helvetica,Arial,sans-serif" font-weight="900" font-size="23" fill="#3b1d35">1</text></g>',
    "rocket": '<g class="fly"><g transform="translate(196 62) rotate(38)"><path d="M-8 28q8 26 16 0z" class="flame" fill="#ff8a3d"/><path d="M0-40q22 20 16 66h-32q-6-46 16-66z" fill="#fff" stroke="#3b1d35" stroke-width="4"/><path d="M-16 8l-13 20 14-2zM16 8l13 20-14-2z" fill="#e5484d" stroke="#3b1d35" stroke-width="3.500"/><circle cy="-6" r="7" fill="#5bb8f5" stroke="#3b1d35" stroke-width="3.500"/></g></g>',
    "book": '<g><path d="M120 156q-22-14-48-8v40q26-6 48 8q22-14 48-8v-40q-26-6-48 8z" fill="#fff" stroke="#3b1d35" stroke-width="4" stroke-linejoin="round"/><path d="M120 156v40M82 160q14-2 28 5M82 172q14-2 28 5M158 160q-14-2-28 5M158 172q-14-2-28 5" fill="none" stroke="#b97aa9" stroke-width="3.500"/></g>',
    "confetti": "<g>" + "".join(
        f'<rect class="fall" style="animation-delay:-{(i * 0.37) % 2:.2f}s" x="{14 + (i * 47) % 208}" y="{10 + (i * 29) % 56}" width="9" height="14" rx="2" transform="rotate({i * 41 % 180} {18 + (i * 47) % 208} {17 + (i * 29) % 56})" fill="{["#ff4d6d", "#ffcb3d", "#22b573", "#5b8def", "#ff8a3d"][i % 5]}"/>'
        for i in range(16)) + "</g>",
    "fire": '<g class="flame"><path d="M120 24q46 34 40 66q24-10 20-30q34 60-4 100H64q-38-40-4-100q-4 20 20 30q-6-32 40-66z" fill="#ff8a3d"/><path d="M120 62q28 24 24 50q14-6 14-18q16 44-10 66H92q-26-22-10-66q0 12 14 18q-4-26 24-50z" fill="#ffcb3d"/></g>',
    "sparks": '<g class="twinkle" stroke="#f5a524" stroke-width="7" stroke-linecap="round"><path d="M44 62l-14-12M196 62l14-12M120 34V16M78 42l-8-16M162 42l8-16"/></g>',
    "spinner": '<g transform="translate(190 62)"><circle r="22" fill="none" stroke="#e4c4dc" stroke-width="9"/><path class="spin" d="M0-22a22 22 0 0 1 22 22" fill="none" stroke="#5b8def" stroke-width="9" stroke-linecap="round"/></g>',
    "dots": '<g><rect x="146" y="26" width="84" height="44" rx="22" fill="#fff" stroke="#3b1d35" stroke-width="4"/><circle class="d1" cx="168" cy="48" r="6"/><circle class="d2" cx="188" cy="48" r="6"/><circle class="d3" cx="208" cy="48" r="6"/></g>',
    "boom": '<g class="boom"><path d="M120 4l16 22 26-14-1 28 30 2-19 22 22 20H46l22-20-19-22 30-2-1-28 26 14z" fill="#ffcb3d" stroke="#ff8a3d" stroke-width="6" stroke-linejoin="round"/></g>',
}
PROPS |= {
    "santa": '<g class="body"><path d="M66 74q8-54 62-54q34 2 58 34q-22-6-32 20z" fill="#e5484d" stroke="#3b1d35" stroke-width="4" stroke-linejoin="round"/><circle cx="188" cy="58" r="12" fill="#fff" stroke="#3b1d35" stroke-width="4"/><rect x="56" y="66" width="128" height="22" rx="11" fill="#fff" stroke="#3b1d35" stroke-width="4"/></g>',
    "lixi": '<g><rect x="92" y="138" width="56" height="58" rx="5" fill="#e5282e" stroke="#3b1d35" stroke-width="4"/><path d="M92 146q28 24 56 0" fill="none" stroke="#ffcb3d" stroke-width="4"/><circle cx="120" cy="164" r="10" fill="#ffcb3d" stroke="#3b1d35" stroke-width="3"/></g>',
    "gift": '<g><rect x="88" y="150" width="64" height="44" rx="4" fill="#22b573" stroke="#3b1d35" stroke-width="4"/><path d="M120 150v44M88 168h64" stroke="#ffcb3d" stroke-width="8"/><path d="M120 150q-26-20-22-4q4 6 22 4q26-20 22-4q-4 6-22 4z" fill="#ffcb3d" stroke="#3b1d35" stroke-width="3.500"/></g>',
    "popcorn": '<g><path d="M90 158h60l-7 38H97z" fill="#fff" stroke="#3b1d35" stroke-width="4" stroke-linejoin="round"/><path d="M104 160l3 34M120 160v34M136 160l-3 34" stroke="#e5484d" stroke-width="7"/><g class="floatB" fill="#ffe08a" stroke="#3b1d35" stroke-width="3"><circle cx="98" cy="154" r="9"/><circle cx="114" cy="149" r="10"/><circle cx="130" cy="150" r="10"/><circle cx="144" cy="155" r="8"/></g></g>',
    "clock": '<g transform="translate(190 62)"><circle r="28" fill="#fff" stroke="#e5484d" stroke-width="7"/><path d="M0 0v-17" stroke="#3b1d35" stroke-width="5" stroke-linecap="round"/><path class="spin" d="M0 0h13" stroke="#3b1d35" stroke-width="5" stroke-linecap="round"/><path d="M-22-28l-9 8M22-28l9 8" stroke="#3b1d35" stroke-width="6" stroke-linecap="round"/></g>',
    "money": '<g>' + "".join(f'<g class="fall" style="animation-delay:-{i * .4:.1f}s"><rect x="{16 + i * 44}" y="{14 + i * 23 % 40}" width="34" height="19" rx="3" fill="#7bd389" stroke="#3b1d35" stroke-width="3"/><circle cx="{33 + i * 44}" cy="{23.5 + i * 23 % 40}" r="5" fill="#fff"/></g>' for i in range(5)) + '</g>',
    "steam": '<g class="twinkle" fill="#fff" stroke="#3b1d35" stroke-width="3.500"><path d="M44 70q-18-4-12-18q8-10 18-2q14-6 14 10q0 10-20 10z"/><path d="M196 70q18-4 12-18q-8-10-18-2q-14-6-14 10q0 10 20 10z"/></g>',
}
BEHIND = {"fire", "boom", "confetti", "money"}
FLAT_TOP = '<ellipse cx="120" cy="74" rx="60" ry="19" fill="#e9b8db" stroke="#3b1d35" stroke-width="4"/><ellipse cx="120" cy="74" rx="38" ry="10" fill="#d99ac8"/>'


# character -> (limb colour, caption colour, drawn behind the body, body, drawn over the face)
FEET = '<path d="M100 192v10M140 192v10" stroke="LIMB" stroke-width="13" stroke-linecap="round"/>'
CHARACTERS = {
    "drum": ("#7e3e70", "#7e3e70", FEET,
             '<path d="M60 74v106q0 19 60 19t60-19V74z" fill="url(#b)" stroke="#3b1d35" stroke-width="4"/>'
             '<path d="M60 92q0 18 60 18t60-18M60 160q0 18 60 18t60-18" fill="none" stroke="#7e3e70" stroke-width="3.500" opacity=".55"/>' + FLAT_TOP, ""),
    "cat": ("#d9772b", "#b4541a",
            '<g class="tail"><path d="M174 176q44 4 34-40" fill="none" stroke="#3b1d35" stroke-width="20" stroke-linecap="round"/><path d="M174 176q44 4 34-40" fill="none" stroke="#f39a4a" stroke-width="12" stroke-linecap="round"/></g>' + FEET,
            '<path d="M66 100l2-56 38 26M174 100l-2-56-38 26" fill="#f39a4a" stroke="#3b1d35" stroke-width="4" stroke-linejoin="round"/><path d="M76 78l1-18 14 10M164 78l-1-18-14 10" fill="#ffc2b0"/>'
            '<path d="M60 116q0-52 60-52t60 52v42q0 41-60 41t-60-41z" fill="#f39a4a" stroke="#3b1d35" stroke-width="4"/><path d="M120 66v18M104 68l2 13M136 68l-2 13" stroke="#c9651f" stroke-width="7" stroke-linecap="round"/><ellipse cx="120" cy="176" rx="30" ry="19" fill="#ffe3c4"/>',
            '<path d="M115 128h10l-5 6z" fill="#e0526b"/><path d="M70 126l-22-5M70 135l-22 3M170 126l22-5M170 135l22 3" stroke="#3b1d35" stroke-width="3" stroke-linecap="round"/>'),
    "robot": ("#4a6fb0", "#2f5597", FEET,
              '<path d="M120 70V46" stroke="#3b1d35" stroke-width="6"/><circle class="twinkle" cx="120" cy="40" r="10" fill="#ff5d73" stroke="#3b1d35" stroke-width="4"/>'
              '<rect x="50" y="108" width="140" height="30" rx="9" fill="#4a6fb0" stroke="#3b1d35" stroke-width="4"/><rect x="60" y="68" width="120" height="130" rx="26" fill="#8fb3e8" stroke="#3b1d35" stroke-width="4"/>'
              '<rect x="72" y="90" width="96" height="74" rx="20" fill="#eef5ff" stroke="#3b1d35" stroke-width="3.500"/><circle cx="100" cy="181" r="5" fill="#ffcb3d"/><circle cx="120" cy="181" r="5" fill="#22b573"/><circle cx="140" cy="181" r="5" fill="#ff5d73"/>', ""),
    "duck": ("#e5a50a", "#a06a00", '<path d="M100 192v10M140 192v10" stroke="#f0802b" stroke-width="13" stroke-linecap="round"/>',
             '<path d="M112 66q-14-22 4-26q-2 10 8 12q2-10 12-8q-2 14-10 22z" fill="#ffd84d" stroke="#3b1d35" stroke-width="4" stroke-linejoin="round"/>'
             '<path d="M62 124q0-60 58-60t58 60q6 75-58 75t-58-75z" fill="#ffd84d" stroke="#3b1d35" stroke-width="4"/><ellipse cx="120" cy="180" rx="34" ry="14" fill="#fff0b3"/>', ""),
    "boba": ("#a8703f", "#8a5225",
             '<path d="M136 74l12-54" stroke="#3b1d35" stroke-width="17" stroke-linecap="round"/><path d="M136 74l12-54" stroke="#ff7d95" stroke-width="9" stroke-linecap="round"/>' + FEET,
             '<path d="M60 84h120l-11 104q-1 11-13 11H84q-12 0-13-11z" fill="#edcba0" stroke="#3b1d35" stroke-width="4" stroke-linejoin="round"/>'
             '<g fill="#4a2a1c"><circle cx="86" cy="184" r="8"/><circle cx="104" cy="188" r="8"/><circle cx="123" cy="184" r="8"/><circle cx="141" cy="188" r="8"/><circle cx="154" cy="180" r="7"/><circle cx="95" cy="171" r="7"/><circle cx="146" cy="171" r="7"/></g>'
             '<rect x="52" y="70" width="136" height="19" rx="9" fill="#fff" stroke="#3b1d35" stroke-width="4"/>', ""),
    "ghost": ("#a99bd6", "#5f4fa0", "",
              '<path d="M60 122q0-60 60-60t60 60v78l-20-14-20 14-20-14-20 14-20-14-20 14z" fill="#ece7ff" stroke="#3b1d35" stroke-width="4" stroke-linejoin="round"/>'
              '<text x="120" y="178" text-anchor="middle" font-family="Consolas,Menlo,monospace" font-size="22" font-weight="700" fill="#a99bd6">NULL</text>', ""),
}
BEAK = {
    True: '<path d="M100 138q20-12 40 0q-4 22-20 22t-20-22z" fill="#f0802b" stroke="#3b1d35" stroke-width="4" stroke-linejoin="round"/><path d="M106 143q14-6 28 0q-4 10-14 10t-14-10z"/>',
    False: '<path d="M98 142q22-16 44 0q-22 15-44 0z" fill="#f0802b" stroke="#3b1d35" stroke-width="4" stroke-linejoin="round"/>',
}


def svg(eyes: str, mouth: str, arms: str, prop: str, caption: str, css: str = "", character: str = "drum") -> str:
    limb, ink, under, shape, over = CHARACTERS[character]
    limbs, under = ARMS[arms].replace("#7e3e70", limb), under.replace("LIMB", limb)
    lips = BEAK[mouth in {"open", "cry", "o"}] if character == "duck" else MOUTHS[mouth]
    front = prop in {"coffee", "laptop", "book", "trophy", "bigheart", "lixi", "gift", "popcorn"}
    art, behind = PROPS[prop], prop in BEHIND
    text = (f'<text x="120" y="229" text-anchor="middle" font-family="Segoe UI,Roboto,Helvetica,Arial,sans-serif" '
            f'font-weight="900" font-size="{30 if len(caption) <= 11 else 25}" fill="{ink}">{caption}</text>') if caption else ""
    base = ".ln{fill:none;stroke:#3b1d35;stroke-width:5.500;stroke-linecap:round;stroke-linejoin:round}"
    # Always moving, like a GIF: a learner picked it for that (Windows with animations off would show it frozen).
    s = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" width="240" height="240">'
        '<defs><linearGradient id="b" x1="0" x2="1"><stop stop-color="#cf8bbd"/><stop offset=".55" stop-color="#b566a2"/><stop offset="1" stop-color="#974c86"/></linearGradient>'
        '<filter id="o" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="4.500" result="d"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="w"/><feMerge><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
        f"<style>{base}{css}</style>"
        f'<g filter="url(#o)" fill="{INK}">{art if behind else ""}'
        f'<g class="body">{under}{"" if front else limbs}{shape}'
        '<g fill="#ff9db8" opacity=".75"><ellipse cx="80" cy="136" rx="9" ry="6"/><ellipse cx="160" cy="136" rx="9" ry="6"/></g>'
        f"<g>{EYES[eyes]}{lips}{over}</g>"
        f'{art if front else ""}{limbs if front else ""}</g>'
        f'{"" if behind or front else art}{text}</g></svg>'
    )
    return s.replace(".500", ".5").replace(".600", ".6").replace(".300", ".3")


def anim(cls: str, name: str, secs: float, frames: str, origin: str = "center", extra: str = "ease-in-out") -> str:
    return (f"@keyframes {name}{{{frames}}}.{cls}{{animation:{name} {secs}s {extra} infinite;"
            f"transform-box:fill-box;transform-origin:{origin}}}")


BLINK = anim("blink", "bl", 3.2, "0%,92%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}")
FLOAT = anim("floatA", "fa", 1.6, "0%,100%{transform:translateY(5px)}50%{transform:translateY(-9px)}") + anim(
    "floatB", "fb", 1.9, "0%,100%{transform:translateY(-7px)}50%{transform:translateY(6px)}")
BEAT = anim("beat", "bt", 0.8, "0%,100%{transform:scale(1)}35%{transform:scale(1.22)}")
TWINKLE = anim("twinkle", "tw", 0.7, "0%,100%{transform:scale(1);opacity:1}50%{transform:scale(.8);opacity:.6}")
FALL = anim("fall", "fl", 2, "0%{translate:0 -40px;opacity:0}15%{opacity:1}85%{opacity:1}100%{translate:0 170px;opacity:0}", extra="linear")
FLAME = anim("flame", "fm", 0.5, "0%,100%{transform:scale(1)}50%{transform:scale(.94,1.08)}", "bottom")
TEARS = anim("tearA", "ta", 1, "0%{transform:translateY(-4px);opacity:1}100%{transform:translateY(46px);opacity:0}", extra="ease-in") + anim(
    "tearB", "tb", 1, "0%{transform:translateY(-4px);opacity:1}100%{transform:translateY(46px);opacity:0}", extra="ease-in .45s")
ARM_UP = anim("armR", "ar", 0.5, "0%,100%{transform:rotate(-8deg)}50%{transform:rotate(18deg)}", "bottom left") + anim(
    "armL", "al", 0.5, "0%,100%{transform:rotate(8deg)}50%{transform:rotate(-18deg)}", "bottom right")
JUMP = anim("body", "jp", 0.7, "0%,100%{transform:translateY(4px) scale(1.04,.95)}50%{transform:translateY(-20px) scale(.98,1.03)}", "bottom")
SWAY = anim("body", "sw", 0.9, "0%,100%{transform:rotate(-8deg)}50%{transform:rotate(8deg)}", "bottom")
SHAKE = anim("body", "sh", 0.24, "0%,100%{transform:translateX(-3px)}50%{transform:translateX(3px)}")
BREATHE = anim("body", "br", 2.6, "0%,100%{transform:scale(1)}50%{transform:scale(1.03,.96)}", "bottom")
ZZZ = anim("z1", "z1", 2, "0%{transform:translateY(12px);opacity:0}50%{opacity:1}100%{transform:translateY(-10px);opacity:0}") + anim(
    "z2", "z2", 2, "0%{transform:translateY(12px);opacity:0}50%{opacity:1}100%{transform:translateY(-10px);opacity:0}", extra="ease-in-out .6s")
DOTS = "".join(anim(f"d{i}", f"d{i}", 1, "0%,60%,100%{transform:translateY(0)}30%{transform:translateY(-8px)}", extra=f"ease-in-out {i * 0.15:.2f}s") for i in (1, 2, 3))
SPIN = "@keyframes sp{to{transform:rotate(360deg)}}.spin{animation:sp .9s linear infinite}"
FLY = anim("fly", "fy", 1.1, "0%,100%{transform:translate(-6px,6px)}50%{transform:translate(8px,-10px)}")
CRAWL = anim("crawl", "cr", 1.6, "0%,100%{transform:translate(-10px,6px) rotate(-10deg)}50%{transform:translate(8px,-8px) rotate(12deg)}")
BOOM = anim("boom", "bm", 0.9, "0%,100%{transform:scale(.8)}50%{transform:scale(1.08)}", "bottom")
LOOK = anim("look", "lk", 2, "0%,100%{transform:translateX(-7px)}50%{transform:translateX(2px)}")
TALK = anim("talk", "tk", 0.6, "0%,100%{transform:scaleY(1)}50%{transform:scaleY(.5)}")

# id, English label, Vietnamese label, extra search words, eyes, mouth, arms, prop, caption
STICKERS = [
    ("hello", "Hello", "Chào bạn", "hi chao xin", "dot", "open", "wave", "none", "Chào bạn!"),
    ("thanks", "Thank you", "Cảm ơn", "cam on thank", "happy", "smile", "hold", "bigheart", "Cảm ơn!"),
    ("great", "Great job", "Giỏi quá", "gioi hay good", "star", "open", "up", "none", "Giỏi quá!"),
    ("accepted", "Accepted", "Accepted", "dung ac pass", "happy", "open", "up", "check", "Accepted!"),
    ("wrong", "Wrong answer", "Sai mất rồi", "sai wa loi", "x", "wavy", "down", "cross", "Sai mất rồi"),
    ("help", "Help", "Cứu với", "cuu giup sos", "wide", "cry", "up", "sweat", "Cứu với!"),
    ("confused", "Confused", "Khó hiểu ghê", "kho hieu hoi", "up", "wavy", "think", "question", "Khó hiểu ghê"),
    ("idea", "Got it", "À ra rồi", "a ra roi hieu y tuong", "star", "open", "wave", "bulb", "À, ra rồi!"),
    ("fighting", "You can do it", "Cố lên", "co len fighting", "wink", "open", "up", "sparks", "Cố lên!"),
    ("ok", "OK", "OK luôn", "ok duoc dong y", "wink", "smile", "wave", "check", "OK luôn"),
    ("love", "Love it", "Yêu quá", "yeu thich tim heart", "heart", "open", "down", "hearts", "Yêu quá"),
    ("coffee", "Coffee first", "Cà phê đã", "ca phe nghi", "closed", "smile", "hold", "coffee", "Cà phê đã"),
    ("coding", "Writing SQL", "Đang code", "code laptop lam bai", "dot", "smile", "hold", "laptop", "Đang code"),
    ("study", "Studying", "Đang học", "hoc sach bai", "dot", "flat", "hold", "book", "Đang học"),
    ("bug", "A bug again", "Lại bug", "bug loi", "x", "sad", "hips", "bug", "Lại bug!"),
    ("fast", "So fast", "Nhanh quá", "nhanh rocket", "star", "open", "up", "rocket", "Nhanh quá!"),
    ("top", "Top 1", "Top 1", "cup vo dich rank", "happy", "open", "hold", "trophy", "Top 1!"),
    ("sorry", "Sorry", "Xin lỗi nha", "xin loi", "closed", "sad", "hold", "sweat", "Xin lỗi nha"),
    ("sad", "Sad", "Hu hu", "buon khoc", "closed", "cry", "down", "tears", "Hu hu"),
    ("sleepy", "Sleepy", "Buồn ngủ", "buon ngu met", "closed", "o", "down", "zzz", "Buồn ngủ"),
]
GIFS = [
    ("party", "Party", "Ăn mừng", "an mung chuc", "happy", "open", "up", "confetti", "", FALL + JUMP + ARM_UP),
    ("dance", "Dance", "Nhảy múa", "nhay mua vui", "happy", "open", "up", "none", "", SWAY + ARM_UP),
    ("wave", "Waving", "Vẫy tay", "chao hi bye", "dot", "open", "wave", "none", "", ARM_UP + BREATHE + BLINK),
    ("love", "Love", "Thả tim", "yeu tim heart", "heart", "open", "hips", "hearts", "", FLOAT + BEAT + BREATHE),
    ("laugh", "Laughing", "Cười lăn", "cuoi haha lol", "happy", "open", "hips", "tears", "Ha ha ha!", SHAKE + TEARS),
    ("cry", "Crying", "Khóc", "khoc buon hu", "closed", "cry", "down", "tears", "", TEARS + BREATHE),
    ("fire", "On fire", "Cháy quá", "chay lua dinh", "star", "open", "up", "fire", "Cháy quá!", FLAME + ARM_UP + TWINKLE),
    ("mindblown", "Mind blown", "Nổ não", "no nao wow bat ngo", "wide", "o", "up", "boom", "", BOOM + SHAKE + ARM_UP),
    ("loading", "Query running", "Query đang chạy", "doi cho loading", "up", "flat", "hips", "spinner", "Đang chạy...", SPIN + LOOK + BREATHE),
    ("typing", "Typing", "Đang gõ", "go nhan tin", "dot", "smile", "hold", "dots", "", DOTS + BLINK + BREATHE),
    ("thinking", "Thinking", "Suy nghĩ", "nghi hoi kho hieu", "up", "wavy", "think", "question", "", FLOAT + LOOK),
    ("idea", "Idea", "Sáng ý", "y tuong bulb hieu", "star", "open", "wave", "bulb", "", TWINKLE + JUMP + ARM_UP + anim("glow", "gl", 0.9, "0%,100%{transform:scale(1)}50%{transform:scale(1.12)}", "bottom")),
    ("rocket", "Rocket", "Bay lên", "nhanh bay tien bo", "happy", "open", "up", "rocket", "", FLY + FLAME + ARM_UP),
    ("bughunt", "Bug hunt", "Đuổi bug", "bug loi", "wide", "wavy", "up", "bug", "", CRAWL + SHAKE + ARM_UP),
    ("sleep", "Sleeping", "Ngủ gật", "ngu met", "closed", "o", "down", "zzz", "", ZZZ + BREATHE + TALK),
    ("accepted", "Accepted", "Accepted", "dung ac pass", "star", "open", "up", "check", "Accepted!", JUMP + TWINKLE + anim("pop", "pp", 0.7, "0%,100%{transform:scale(1)}50%{transform:scale(1.2)}")),
]

TAIL = anim("tail", "tl", 0.8, "0%,100%{transform:rotate(-7deg)}50%{transform:rotate(9deg)}", "bottom left")
HOVER = anim("body", "hv", 1.8, "0%,100%{transform:translateY(6px)}50%{transform:translateY(-10px)}")

# The other characters: pack -> rows as above (stickers: no css).
MORE_STICKERS = {
    "cat": [
        ("cat-hi", "Meow, hi", "Meo, chào", "meo cat chao hi", "happy", "smile", "wave", "none", "Meo~ chào!"),
        ("cat-love", "Love you", "Thương ghê", "meo cat yeu tim", "heart", "smile", "hold", "bigheart", "Thương ghê"),
        ("cat-popcorn", "Watching", "Ngồi hóng", "meo cat hong drama", "wide", "smile", "hold", "popcorn", "Ngồi hóng"),
        ("cat-angry", "Grumpy", "Dỗi rồi", "meo cat gian doi", "angry", "sad", "hips", "steam", "Dỗi rồi!"),
        ("cat-cool", "Cool", "Chuyện nhỏ", "meo cat ngau kinh", "cool", "smile", "hips", "none", "Chuyện nhỏ"),
        ("cat-sleep", "Good night", "Ngủ ngon", "meo cat ngu", "closed", "smile", "down", "zzz", "Ngủ ngon"),
        ("cat-please", "Please", "Năn nỉ đó", "meo cat xin please", "up", "sad", "hold", "tears", "Năn nỉ đó"),
    ],
    "robot": [
        ("bot-ok", "Processed", "Đã xử lý", "robot ok xong", "happy", "smile", "wave", "check", "Đã xử lý!"),
        ("bot-error", "Error 404", "Lỗi 404", "robot loi error", "x", "wavy", "down", "cross", "Lỗi 404"),
        ("bot-code", "Coding", "Đang tính", "robot code laptop", "dot", "flat", "hold", "laptop", "Đang tính..."),
        ("bot-idea", "Suggestion", "Có gợi ý", "robot y tuong hint", "star", "open", "wave", "bulb", "Có gợi ý!"),
        ("bot-what", "Does not compute", "Hả gì cơ", "robot khong hieu hoi", "wide", "o", "think", "question", "Hả? Gì cơ?"),
        ("bot-battery", "Low battery", "Hết pin", "robot met het pin", "closed", "flat", "down", "zzz", "Hết pin"),
    ],
    "duck": [
        ("duck-debug", "Debug duck", "Vịt debug", "vit duck debug bug", "dot", "smile", "hips", "bug", "Vịt debug"),
        ("duck-listen", "I am listening", "Kể nghe coi", "vit duck nghe ke", "wink", "smile", "think", "none", "Kể nghe coi"),
        ("duck-deadline", "Deadline", "Deadline dí", "vit duck deadline tre", "wide", "cry", "up", "clock", "Deadline dí!"),
        ("duck-cool", "Easy", "Dễ ợt", "vit duck ngau de", "cool", "smile", "hips", "none", "Dễ ợt"),
        ("duck-cry", "Failed again", "Lại tạch", "vit duck khoc rot", "closed", "cry", "down", "tears", "Lại tạch"),
        ("duck-gift", "For you", "Tặng bạn", "vit duck qua gift", "happy", "smile", "hold", "gift", "Tặng bạn"),
    ],
    "boba": [
        ("boba-treat", "My treat", "Để tui bao", "tra sua boba bao", "happy", "open", "wave", "none", "Để tui bao!"),
        ("boba-invite", "Milk tea?", "Trà sữa hông", "tra sua boba ru", "wink", "smile", "up", "hearts", "Trà sữa hông?"),
        ("boba-fresh", "Recharged", "Nạp năng lượng", "tra sua boba khoe", "star", "open", "up", "sparks", "Nạp pin xong"),
        ("boba-broke", "Broke", "Hết tiền", "tra sua boba het tien ngheo", "closed", "sad", "down", "tears", "Hết tiền"),
        ("boba-rich", "Payday", "Có lương", "tra sua boba luong tien giau", "star", "open", "up", "money", "Có lương!"),
    ],
    "ghost": [
        ("null-boo", "Boo", "Hù", "ma ghost null hu", "wide", "open", "up", "none", "Hù!"),
        ("null-empty", "Head is NULL", "Đầu trống rỗng", "ma ghost null trong", "up", "flat", "down", "question", "Đầu rỗng"),
        ("null-gone", "Vanished", "Lặn đây", "ma ghost null bien mat", "wink", "smile", "wave", "none", "Lặn đây~"),
        ("null-night", "Up all night", "Thức đêm", "ma ghost null thuc khuya dem", "closed", "wavy", "hold", "coffee", "Thức đêm"),
    ],
    "holiday": [
        ("xmas", "Merry Christmas", "Giáng sinh vui vẻ", "noel giang sinh christmas", "happy", "open", "up", "santa", "Noel vui vẻ!"),
        ("newyear", "Happy New Year", "Chúc mừng năm mới", "tet nam moi new year", "star", "open", "up", "confetti", "Năm mới vui!"),
        ("lixi", "Lucky money", "Lì xì nè", "tet li xi lixi", "happy", "smile", "hold", "lixi", "Lì xì nè!"),
        ("birthday", "Happy birthday", "Chúc mừng sinh nhật", "sinh nhat birthday qua", "happy", "open", "hold", "gift", "Sinh nhật vui"),
    ],
}
HOLIDAY_CHARACTER = {"xmas": "cat", "newyear": "robot", "lixi": "cat", "birthday": "boba"}
MORE_GIFS = {
    "cat": [
        ("cat-dance", "Cat dance", "Mèo nhảy", "meo cat nhay mua", "happy", "smile", "up", "none", "", SWAY + ARM_UP + TAIL),
        ("cat-popcorn", "Watching", "Mèo hóng", "meo cat hong drama", "up", "smile", "hold", "popcorn", "", LOOK + FLOAT + TAIL),
        ("cat-love", "Cat love", "Mèo thả tim", "meo cat yeu tim", "heart", "smile", "hips", "hearts", "", FLOAT + BEAT + TAIL),
        ("cat-angry", "Angry cat", "Mèo giận", "meo cat gian", "angry", "sad", "hips", "steam", "Hừmmm!", SHAKE + TWINKLE + TAIL),
    ],
    "robot": [
        ("bot-dance", "Robot dance", "Robot nhảy", "robot nhay mua", "happy", "open", "up", "none", "", SWAY + ARM_UP + TWINKLE),
        ("bot-loading", "Computing", "Robot đang tính", "robot loading cho doi", "up", "flat", "hold", "laptop", "Đang tính...", LOOK + BREATHE + TWINKLE),
        ("bot-crash", "Crashed", "Robot sập", "robot loi crash", "x", "wavy", "up", "boom", "", BOOM + SHAKE + ARM_UP + TWINKLE),
    ],
    "duck": [
        ("duck-run", "Deadline run", "Vịt chạy deadline", "vit duck deadline chay", "wide", "open", "up", "clock", "Chạy lẹ!", SHAKE + ARM_UP + SPIN),
        ("duck-jump", "Happy duck", "Vịt vui", "vit duck vui nhay", "happy", "open", "up", "none", "", JUMP + ARM_UP),
        ("duck-party", "Duck party", "Vịt ăn mừng", "vit duck an mung", "cool", "open", "up", "confetti", "", FALL + SWAY + ARM_UP),
    ],
    "boba": [
        ("boba-shake", "Shake it", "Lắc trà sữa", "tra sua boba lac", "happy", "open", "up", "none", "", SWAY + ARM_UP),
        ("boba-rich", "Raining money", "Mưa tiền", "tra sua boba tien luong giau", "star", "open", "up", "money", "", FALL + JUMP + ARM_UP + TWINKLE),
    ],
    "ghost": [
        ("null-float", "Floating NULL", "Ma NULL bay", "ma ghost null bay", "dot", "smile", "wave", "none", "", HOVER + ARM_UP + BLINK),
        ("null-boo", "Boo", "Hù", "ma ghost null hu", "wide", "open", "up", "none", "Hù!", BOOM.replace(".boom", ".body") + ARM_UP),
    ],
    "holiday": [
        ("xmas", "Merry Christmas", "Giáng sinh vui vẻ", "noel giang sinh christmas", "happy", "open", "wave", "santa", "Noel vui vẻ!", BREATHE + ARM_UP + TAIL),
        ("newyear", "Happy New Year", "Chúc mừng năm mới", "tet nam moi new year", "star", "open", "up", "confetti", "Năm mới vui!", FALL + JUMP + ARM_UP + TWINKLE),
    ],
}
SANS = "Segoe UI,Roboto,Helvetica,Arial,sans-serif"
MONO = "Consolas,Menlo,monospace"
# id, English, Vietnamese, words, lines on the card, card colour, text colour, font, tilt
WORDS = [
    ("w-coffee", "SELECT coffee", "SELECT cà phê", "sql ca phe select", ["SELECT *", "FROM cà_phê;"], "#2b2140", "#9ff0c1", MONO, -5),
    ("w-null", "NULL is not 0", "NULL khác 0", "sql null khac", ["NULL ≠ 0"], "#5f4fa0", "#fff", MONO, 4),
    ("w-where", "WHERE is my bug", "Bug ở đâu", "sql where bug", ["WHERE bug", "IS NOT NULL"], "#17324d", "#ffd84d", MONO, -4),
    ("w-join", "JOIN us", "JOIN cùng không", "sql join nhom", ["INNER JOIN", "học nhóm?"], "#0f6b5c", "#fff", MONO, 5),
    ("w-works", "It runs, ship it", "Chạy được là được", "chay duoc ok", ["Chạy được", "là được!"], "#ffcb3d", "#3b1d35", SANS, -6),
    ("w-top", "The best", "Đỉnh của chóp", "dinh chop gioi", ["Đỉnh của", "chóp!"], "#e5484d", "#fff", SANS, 5),
    ("w-deadline", "Deadline is here", "Deadline tới rồi", "deadline tre", ["Deadline", "tới rồi!"], "#ff8a3d", "#3b1d35", SANS, -4),
    ("w-100", "100 points", "100 điểm", "100 diem tram", ["100", "điểm!"], "#fff", "#e5282e", SANS, -8),
    ("w-hong", "Following", "Hóng", "hong cham theo doi", ["Hóng", "quá nha"], "#a85c97", "#fff", SANS, 5),
    ("w-gg", "Speechless", "Hết cứu", "het cuu bo tay", ["Hết cứu", "luôn á"], "#3b1d35", "#ffcb3d", SANS, -5),
]
JUMPING = [("t-wow", "Wow", "Wow", "wow bat ngo", "WOW!", "#e5484d"), ("t-haha", "Haha", "Haha", "cuoi haha", "HAHA", "#ff8a3d"),
           ("t-go", "Go go go", "Tiến lên", "tien len go", "GO GO", "#22b573"), ("t-ok", "OK", "OK", "ok duoc", "OK!!", "#5b8def")]


def frame(inner: str, css: str = "") -> str:
    """A picture without a character, with the same white die-cut edge."""
    head = svg("dot", "smile", "down", "none", "")
    start, end = head.index("<style>"), head.index("</style>")
    return head[:start] + f"<style>{css}" + head[end:head.index('<g class="body">')] + inner + "</g></svg>"


def word_card(lines: list[str], back: str, ink: str, font: str, tilt: int) -> str:
    size = min(58, int(196 / (max(map(len, lines)) * (0.56 if font == MONO else 0.58))))
    step, top = size * 1.15, 120 - (len(lines) - 1) * size * 1.15 / 2 + size * 0.34
    height = len(lines) * step + 44
    rows = "".join(f'<text x="120" y="{top + i * step:.0f}" text-anchor="middle" font-family="{font}" font-weight="900" font-size="{size}" fill="{ink}">{line}</text>' for i, line in enumerate(lines))
    return frame(f'<g transform="rotate({tilt} 120 120)"><rect x="10" y="{120 - height / 2:.0f}" width="220" height="{height:.0f}" rx="20" fill="{back}" stroke="{INK}" stroke-width="5"/>{rows}</g>')


def jumping_word(word: str, colour: str) -> str:
    size, letters = 74 if len(word) < 5 else 62, [c for c in word]
    step = 200 / len(letters)
    css = anim("l", "lt", 0.7, "0%,100%{transform:translateY(12px) rotate(-6deg)}50%{transform:translateY(-22px) rotate(7deg) scale(1.1)}")
    return frame("".join(f'<text class="l" style="animation-delay:{i * 0.1:.1f}s" x="{20 + step * (i + .5):.0f}" y="146" text-anchor="middle" font-family="{SANS}" font-weight="900" font-size="{size}" fill="{colour}" stroke="{INK}" stroke-width="4" paint-order="stroke">{c}</text>' for i, c in enumerate(letters)), css)


PANEL = f'<rect x="18" y="34" width="204" height="172" rx="18" fill="#fff" stroke="{INK}" stroke-width="5"/>'
CHARTS = [
    ("c-up", "Going up", "Tăng trưởng", "bieu do tang doanh thu chart", PANEL + "".join(
        f'<rect class="bar" style="animation-delay:{i * .15:.2f}s" x="{42 + i * 42}" y="{150 - i * 26}" width="30" height="{36 + i * 26}" rx="5" fill="{c}"/>' for i, c in enumerate(["#e4c4dc", "#cf8bbd", "#a85c97", "#22b573"]))
        + '<path class="twinkle" d="M50 110l50-28 32 8 56-44M166 44l24 0 0 24" fill="none" stroke="#22b573" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
        anim("bar", "ba", 1.6, "0%{transform:scaleY(.15)}45%,85%{transform:scaleY(1)}100%{transform:scaleY(.15)}", "bottom") + TWINKLE),
    ("c-down", "Going down", "Tụt dốc", "bieu do giam doanh thu chart buon", PANEL + '<path d="M42 186h156" stroke="#d6d1dc" stroke-width="4"/><path class="draw" d="M44 70l40 22 30-14 38 58 36 34" fill="none" stroke="#e5484d" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" pathLength="100"/><g class="tearA"><path d="M188 60q-13 18 0 24q13-6 0-24z" fill="#5bb8f5" stroke="#3b1d35" stroke-width="3"/></g>',
        "@keyframes dr{0%{stroke-dashoffset:100}60%,100%{stroke-dashoffset:0}}.draw{stroke-dasharray:100;animation:dr 2s ease-in-out infinite}" + TEARS),
    ("c-pie", "Spinning pie", "Biểu đồ quay", "bieu do tron pie chart quay", '<g transform="translate(120 120)"><g class="spin"><circle r="88" fill="#cf8bbd" stroke="#3b1d35" stroke-width="5"/><path d="M0 0V-88A88 88 0 0 1 76 44z" fill="#ffcb3d" stroke="#3b1d35" stroke-width="5" stroke-linejoin="round"/><path d="M0 0L76 44A88 88 0 0 1-44 76z" fill="#5b8def" stroke="#3b1d35" stroke-width="5" stroke-linejoin="round"/></g></g>',
        SPIN.replace(".9s", "2.4s")),
    ("c-query", "Scanning the table", "Quét bảng", "bang table query quet", PANEL + '<path d="M20 74h200" stroke="#3b1d35" stroke-width="4"/><path d="M36 54h36M96 54h36M156 54h40" stroke="#a85c97" stroke-width="10" stroke-linecap="round"/>' + "".join(
        f'<path d="M36 {98 + i * 27}h36M96 {98 + i * 27}h36M156 {98 + i * 27}h40" stroke="#d6d1dc" stroke-width="9" stroke-linecap="round"/>' for i in range(4))
        + '<rect class="scan" x="26" y="84" width="188" height="27" rx="8" fill="#ffcb3d" opacity=".55"/>',
        "@keyframes sc{0%{transform:translateY(0)}30%{transform:translateY(27px)}60%{transform:translateY(54px)}90%,100%{transform:translateY(81px)}}.scan{animation:sc 1.8s steps(1) infinite}"),
]


def main() -> None:
    lists: dict[str, list[dict[str, str]]] = {"sticker": [], "gif": []}
    if OUT.exists():
        shutil.rmtree(OUT)

    def save(kind: str, pack: str, row: tuple, picture: str) -> None:
        (OUT / kind).mkdir(parents=True, exist_ok=True)
        assert all(m["id"] != row[0] for m in lists[kind]), f"duplicate id {kind}/{row[0]}"
        (OUT / kind / f"{row[0]}.svg").write_text(picture, encoding="utf-8", newline="\n")
        lists[kind].append({"id": row[0], "pack": pack, "en": row[1], "vi": row[2], "words": row[3]})

    for kind, packs in (("sticker", {"drum": STICKERS, **MORE_STICKERS}), ("gif", {"drum": GIFS, **MORE_GIFS})):
        for pack, rows in packs.items():
            for row in rows:
                character = HOLIDAY_CHARACTER[row[0]] if pack == "holiday" else pack
                save(kind, pack, row, svg(*row[4:9], row[9] if len(row) > 9 else "", character))
    for row in WORDS:
        save("sticker", "words", row, word_card(*row[4:]))
    for row in JUMPING:
        save("gif", "words", row, jumping_word(*row[4:]))
    for row in CHARTS:
        save("gif", "chart", row, frame(row[4], row[5]))
    ui = ROOT / "apps/web/src/components/comments/media.json"
    ui.parent.mkdir(exist_ok=True)
    ui.write_text(json.dumps(lists, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    ids = "".join(f'        "{k}/{m["id"]}",\n' for k, items in lists.items() for m in items)
    (ROOT / "apps/api/app/media_ids.py").write_text(
        '# apps/api/app/media_ids.py\n"""Stickers and GIFs a comment may carry. Generated by scripts/authoring/gen_comment_media.py: do not edit."""\n\n'
        f"MEDIA_IDS = frozenset(\n    {{\n{ids}    }}\n)\n", encoding="utf-8", newline="\n")
    total = sum(f.stat().st_size for f in OUT.rglob("*.svg"))
    print(f"{len(lists['sticker'])} stickers, {len(lists['gif'])} gifs, {total // 1024} KB")


if __name__ == "__main__":
    main()
