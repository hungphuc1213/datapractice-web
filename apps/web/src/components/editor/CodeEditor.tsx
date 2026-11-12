// apps/web/src/components/editor/CodeEditor.tsx
// Monaco (VS Code editor). Loaded client-side only; @monaco-editor/react fetches the editor from a CDN.
"use client";

import dynamic from "next/dynamic";
import { useEffect, useRef } from "react";
import type { OnMount } from "@monaco-editor/react";
import { Spinner } from "../ui/States";

const Monaco = dynamic(() => import("@monaco-editor/react"), {
  ssr: false,
  loading: () => (
    <div className="flex h-full items-center gap-2 px-4 text-sm text-slate-500">
      <Spinner /> Loading editor…
    </div>
  ),
});

interface Props {
  value: string;
  onChange: (value: string) => void;
  language: "sql" | "python";
  onRun?: () => void; // Ctrl/Cmd + Enter
  onSubmit?: () => void; // Ctrl/Cmd + Shift + Enter
}

export function CodeEditor({ value, onChange, language, onRun, onSubmit }: Props) {
  // Keep the latest callbacks: Monaco commands are registered once on mount.
  const runRef = useRef(onRun);
  const submitRef = useRef(onSubmit);
  useEffect(() => {
    runRef.current = onRun;
    submitRef.current = onSubmit;
  }, [onRun, onSubmit]);

  const handleMount: OnMount = (editor, monaco) => {
    editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, () => runRef.current?.());
    editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyMod.Shift | monaco.KeyCode.Enter, () => submitRef.current?.());
    editor.focus();
  };

  return (
    <Monaco
      height="100%"
      language={language}
      value={value}
      onChange={(v) => onChange(v ?? "")}
      onMount={handleMount}
      theme="vs"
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
        padding: { top: 8 },
      }}
    />
  );
}
