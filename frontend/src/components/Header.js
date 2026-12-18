
import { Database, Code2 } from "lucide-react";
import "@/styles/Header.css";

export default function Header() {
    return (
        <header className="app-header">
            <div className="header-container">

                <div className="brand">
                    <div className="brand-icon">
                        <Database size={24} />
                    </div>

                    <div className="brand-content">
                        <h1>QueryAI</h1>
                        <p>Natural Language to SQL</p>
                    </div>
                </div>

                <div className="header-actions">
                    <div className="database-status">
                        <span className="status-dot"></span>
                        <span>PostgreSQL</span>
                    </div>

                    <div className="Code2-icon">
                        <Code2 size={21} />
                    </div>
                </div>

            </div>
        </header>
    );
}
