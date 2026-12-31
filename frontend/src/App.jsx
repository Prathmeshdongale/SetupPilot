
import { useState } from "react";

import RequirementForm from "./components/RequirementForm";
import ParameterView from "./components/ParameterView";
import XMLPreview from "./components/XMLPreview";
import ValidationResult from "./components/ValidationResult";

import {
    analyzeRequirement,
    generateXML
} from "./services/api";

function App() {

    const [loading, setLoading] = useState(false);

    const [generating, setGenerating] = useState(false);

    const [analysis, setAnalysis] = useState(null);

    const [parameters, setParameters] = useState(null);

    const [xml, setXml] = useState("");

    const [validation, setValidation] = useState(null);

    const [error, setError] = useState("");

    async function handleAnalyze(requirement) {

        setLoading(true);

        setError("");
        setAnalysis(null);
        setParameters(null);
        setXml("");
        setValidation(null);

        try {

            const result = await analyzeRequirement(requirement);

            setAnalysis(result);

            setParameters(result.parameters);

        } catch (err) {

            setError(err.message);

        } finally {

            setLoading(false);

        }
    }

    async function handleGenerate() {

        setGenerating(true);

        setError("");
        setXml("");
        setValidation(null);

        try {

            const result = await generateXML(parameters);

            setXml(result.xml);

            setValidation(result.validation);

        } catch (err) {

            setError(err.message);

        } finally {

            setGenerating(false);

        }
    }

    return (

        <div className="app">

            <header>

                <div>
                    <h1>SetupPilot</h1>
                    <p>AI Engineering Setting File Copilot</p>
                </div>

                <span className="status">
                    Local AI
                </span>

            </header>

            <main>

                <RequirementForm
                    onAnalyze={handleAnalyze}
                    loading={loading}
                />

                {error && (
                    <div className="error">
                        {error}
                    </div>
                )}

                {analysis && (

                    <div className="panel">

                        <h2>AI Analysis Result</h2>

                        <strong>
                            Status: {analysis.status}
                        </strong>

                        {analysis.missing_fields?.length > 0 && (

                            <div className="warning">

                                <h3>Missing Parameters</h3>

                                <p>
                                    Please provide the following
                                    information in the requirement
                                    and analyze again:
                                </p>

                                <ul>
                                    {analysis.missing_fields.map(field => (
                                        <li key={field}>{field}</li>
                                    ))}
                                </ul>

                            </div>

                        )}

                        {analysis.errors?.length > 0 && (

                            <div className="error">
                                {JSON.stringify(analysis.errors)}
                            </div>

                        )}

                        <h3>Retrieved RAG Documents</h3>

                        {analysis.retrieved_documents?.map(doc => (

                            <div key={doc.id} className="rag-item">
                                <strong>{doc.title}</strong>
                                <p>{doc.content}</p>
                            </div>

                        ))}

                    </div>

                )}

                {parameters && (

                    <ParameterView
                        parameters={parameters}
                        setParameters={setParameters}
                    />

                )}

                {analysis?.status === "ready" && (

                    <button
                        onClick={handleGenerate}
                        disabled={generating}
                    >
                        {generating
                            ? "Generating XML..."
                            : "Generate XML"}
                    </button>

                )}

                {validation && (
                    <ValidationResult result={validation} />
                )}

                {xml && (
                    <XMLPreview xml={xml} />
                )}

            </main>

        </div>
    );
}

export default App;