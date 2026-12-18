
"use client";

import { useState } from "react";
import { Code2, Copy, Check } from "lucide-react";
import "@/styles/SQLPreview.css";

export default function SQLPreview({ sql }) {
    const [copied, setCopied] = useState(false);

    async function handleCopy() {
        try {
            await navigator.clipboard.writeText(sql);

            setCopied(true);

            setTimeout(() => {
                setCopied(false);
            }, 2000);

        } catch (error) {
            console.error("Failed to copy SQL:", error);
        }
    }

    if (!sql) return null;

    return (
        <section className="sql-preview">

            <div className="sql-header">

                <div className="sql-title">
                    <Code2 size={20} />
                    <h3>Generated SQL</h3>
                </div>

                <button
                    className="copy-button"
                    onClick={handleCopy}
                    type="button"
                >
                    {copied ? (
                        <>
                            <Check size={16} />
                            Copied!
                        </>
                    ) : (
                        <>
                            <Copy size={16} />
                            Copy
                        </>
                    )}
                </button>

            </div>

            <div className="sql-code">
                <pre>
                    <code>{sql}</code>
                </pre>
            </div>

            <div className="sql-footer">
                <span>PostgreSQL</span>
                <span>AI-generated query</span>
            </div>

        </section>
    );
}
