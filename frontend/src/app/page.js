
"use client";

import { useState } from "react";
import { AlertCircle, ShieldCheck } from "lucide-react";

import Header from "@/components/Header";
import QueryInput from "@/components/QueryInput";
import SQLPreview from "@/components/SQLPreview";
import ResultsTable from "@/components/ResultsTable";

import { generateSQL } from "@/services/api";

import "@/styles/Home.css";

export default function Home() {
    const [question, setQuestion] = useState("");
    const [result, setResult] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    async function handleSubmit() {
        if (loading || question.trim().length < 3) {
            return;
        }

        try {
            setLoading(true);
            setError("");
            setResult(null);

            const data = await generateSQL(question.trim());

            setResult(data);

            if (!data.success) {
                setError(
                    data.error || "Unable to execute the query."
                );
            }

        } catch (err) {
            setError(
                err.message || "Something went wrong."
            );
        } finally {
            setLoading(false);
        }
    }

    return (
        <div className="app-container">

            <Header />

            <main className="main-container">

                <QueryInput
                    question={question}
                    setQuestion={setQuestion}
                    handleSubmit={handleSubmit}
                    loading={loading}
                />

                {error && (
                    <div className="error-card" role="alert">
                        <AlertCircle size={22} />

                        <div>
                            <h4>Unable to process your query</h4>
                            <p>{error}</p>
                        </div>
                    </div>
                )}

                {result?.generated_sql && (
                    <SQLPreview
                        sql={result.generated_sql}
                    />
                )}

                {result?.success && (
                    <ResultsTable
                        columns={result.columns}
                        rows={result.rows}
                        rowCount={result.row_count}
                    />
                )}

            </main>

            <footer className="app-footer">
                <ShieldCheck size={16} />

                <span>
                    Read-only execution · SQL validation · AI powered
                </span>
            </footer>

        </div>
    );
}
