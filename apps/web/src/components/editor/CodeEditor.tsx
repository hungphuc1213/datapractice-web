// apps/web/src/components/editor/CodeEditor.tsx
// Monaco (VS Code editor). Loaded client-side only; @monaco-editor/react fetches the editor from a CDN.
// Audit B1: until Monaco is ready the code is shown read-only (no blank box, nothing to type into that could be
// overwritten), and `onReady` tells the workspace it may enable Run / Submit.
"use client";

import dynamic from "next/dynamic";
import { useEffect, useRef, useState } from "react";
import type { BeforeMount, OnMount } from "@monaco-editor/react";
import { Spinner } from "../ui/States";

const Monaco = dynamic(() => import("@monaco-editor/react"), { ssr: false, loading: () => null });

interface Props {
  value: string;
  onChange: (value: string) => void;
  language: "sql" | "python" | "shell";
  onRun?: () => void; // Ctrl/Cmd + Enter
  onSubmit?: () => void; // Ctrl/Cmd + Shift + Enter
  onReady?: () => void; // Monaco mounted: typing goes to the real editor from now on
}

export function CodeEditor({ value, onChange, language, onRun, onSubmit, onReady }: Props) {
  const [ready, setReady] = useState(false);
  // Keep the latest callbacks: Monaco commands are registered once on mount.
  const runRef = useRef(onRun);
  const submitRef = useRef(onSubmit);
  useEffect(() => {
    runRef.current = onRun;
    submitRef.current = onSubmit;
  }, [onRun, onSubmit]);

  // Dark editor that matches the ink card around it, with brand rose/violet accents.
  const beforeMount: BeforeMount = (monaco) => {
    monaco.editor.defineTheme("practice-dark", {
      base: "vs-dark",
      inherit: true,
      rules: [
        { token: "keyword", foreground: "e88aa0", fontStyle: "bold" },
        { token: "string", foreground: "a5d6a7" },
        { token: "number", foreground: "f2cc60" },
        { token: "comment", foreground: "6e7681", fontStyle: "italic" },
        { token: "operator", foreground: "d2a8ff" },
      ],
      colors: {
        "editor.background": "#1f1f24",
        "editor.lineHighlightBackground": "#2a2a30",
        "editorLineNumber.foreground": "#4b4b55",
        "editorLineNumber.activeForeground": "#c9a3f2",
        "editorCursor.foreground": "#b98be8",
        "editor.selectionBackground": "#8054b355",
        "editorGutter.background": "#1f1f24",
      },
    });
  };

  const handleMount: OnMount = (editor, monaco) => {
    editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, () => runRef.current?.());
    editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyMod.Shift | monaco.KeyCode.Enter, () => submitRef.current?.());
    editor.focus();
    setReady(true);
    onReady?.();
  };

  return (
    <div className="relative h-full">
      {!ready && (
        // Read-only skeleton: the real code, dimmed, with a spinner (no typing until Monaco is ready).
        <div className="absolute inset-0 z-10 overflow-hidden bg-[#1f1f24]" aria-busy="true">
          <div className="flex items-center gap-2 px-4 pt-3 text-xs text-stone-500">
            <Spinner /> Loading editor…
          </div>
          <pre className="select-none px-4 pt-2 font-mono text-[13px] leading-[19px] text-stone-500/80">{value}</pre>
        </div>
      )}
    <Monaco
      height="100%"
      language={language}
      value={value}
      onChange={(v) => onChange(v ?? "")}
      beforeMount={beforeMount}
      onMount={handleMount}
      theme="practice-dark"
      options={{
        fontSize: 13,
        fontFamily: "var(--font-mono), ui-monospace, monospace",
        minimap: { enabled: false },
        scrollBeyondLastLine: false,
        lineNumbersMinChars: 3,
        renderLineHighlight: "line",
        tabSize: language === "python" ? 4 : 2,
        wordWrap: "on",
        automaticLayout: true,
        padding: { top: 12 },
        cursorBlinking: "smooth",
      }}
    />
    </div>
  );
}
