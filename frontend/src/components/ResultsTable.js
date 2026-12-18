
import { Table2, CheckCircle, Inbox } from "lucide-react";
import "@/styles/ResultsTable.css";

export default function ResultsTable({
    columns = [],
    rows = [],
    rowCount = 0
}) {
    function formatColumnName(column) {
        return column
            .replace(/_/g, " ")
            .replace(/\b\w/g, (char) => char.toUpperCase());
    }

    function formatCellValue(value) {
        if (value === null || value === undefined) {
            return "NULL";
        }

        if (typeof value === "boolean") {
            return value ? "True" : "False";
        }

        if (typeof value === "object") {
            return JSON.stringify(value);
        }

        return String(value);
    }

    return (
        <section className="results-card">

            <div className="results-header">
                <div className="results-title">
                    <Table2 size={20} />
                    <h3>Query Results</h3>
                </div>

                <div className="results-status">
                    <CheckCircle size={16} />
                    <span>Query successful</span>
                </div>
            </div>

            {rows.length > 0 ? (
                <div className="table-container">
                    <table className="results-table">

                        <thead>
                            <tr>
                                <th>#</th>

                                {columns.map((column, index) => (
                                    <th key={index}>
                                        {formatColumnName(column)}
                                    </th>
                                ))}
                            </tr>
                        </thead>

                        <tbody>
                            {rows.map((row, rowIndex) => (
                                <tr key={rowIndex}>
                                    <td>{rowIndex + 1}</td>

                                    {columns.map((column, columnIndex) => (
                                        <td key={columnIndex}>
                                            {formatCellValue(row[column])}
                                        </td>
                                    ))}
                                </tr>
                            ))}
                        </tbody>

                    </table>
                </div>
            ) : (
                <div className="empty-results">
                    <Inbox size={36} />
                    <h4>No results found</h4>
                    <p>
                        Your query executed successfully,
                        but no matching records were found.
                    </p>
                </div>
            )}

            <div className="results-footer">
                <span>
                    {rowCount} {rowCount === 1 ? "row" : "rows"} returned
                </span>

                <span>
                    {columns.length} columns
                </span>
            </div>

        </section>
    );
}
