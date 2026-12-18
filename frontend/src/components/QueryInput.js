
import { Database, Sparkles, LoaderCircle } from "lucide-react";
import "@/styles/QueryInput.css";

const exampleQuestions = [
    "Show me the top 5 customers by total spending",
    "How many orders have been placed?",
    "Show all products in the Electronics category",
    "Which customers have not placed any orders?"
];

export default function QueryInput({
    question,
    setQuestion,
    handleSubmit,
    loading
}) {
    return (
        <section className="query-section">

            <div className="query-intro">
                <h2>Talk to your database.</h2>
                <p>
                    Turn everyday questions into actionable
                    data insights using AI.
                </p>
            </div>

            <form
                className="query-card"
                onSubmit={(e) => {
                    e.preventDefault();
                    handleSubmit();
                }}
            >
                <label htmlFor="question">
                    Ask a question
                </label>

                <textarea
                    id="question"
                    placeholder="What would you like to know about your data?"
                    value={question}
                    onChange={(e) => setQuestion(e.target.value)}
                    disabled={loading}
                />

                <div className="query-actions">

                    <div className="database-info">
                        <Database size={16} />
                        <span>ecommerce</span>
                    </div>

                    <button
                        type="submit"
                        className="generate-button"
                        disabled={
                            loading || question.trim().length < 3
                        }
                    >
                        {loading ? (
                            <>
                                <LoaderCircle
                                    size={18}
                                    className="loading-spinner"
                                />
                                Generating...
                            </>
                        ) : (
                            <>
                                <Sparkles size={18} />
                                Generate SQL
                            </>
                        )}
                    </button>

                </div>
            </form>

            <div className="example-section">
                <p>TRY AN EXAMPLE</p>

                <div className="example-questions">
                    {exampleQuestions.map((example, index) => (
                        <button
                            key={index}
                            type="button"
                            className="example-button"
                            onClick={() => setQuestion(example)}
                            disabled={loading}
                        >
                            {example}
                        </button>
                    ))}
                </div>
            </div>

        </section>
    );
}
