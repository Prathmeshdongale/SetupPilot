
import { useState } from "react";

function RequirementForm({ onAnalyze, loading }) {

    const [requirement, setRequirement] = useState("");

    const sample = `Create a road configuration for Highway Project.
Use a flexible road with 2 lanes.
The carriageway width should be 7 metres.
Left shoulder should be 1.5 metres.
Right shoulder should be 1.5 metres.`;

    function loadSample() {
        setRequirement(sample);
    }

    function submit(e) {

        e.preventDefault();

        if (!requirement.trim()) {
            return;
        }

        onAnalyze(requirement);
    }

    return (

        <form onSubmit={submit} className="panel">

            <h2>Engineering Requirements</h2>

            <p>
                Describe your road configuration in natural language.
            </p>

            <textarea
                rows="8"
                value={requirement}
                onChange={(e) => setRequirement(e.target.value)}
                placeholder="Example: Create a two lane flexible road..."
            />

            <div className="actions">

                <button
                    type="button"
                    className="secondary"
                    onClick={loadSample}
                >
                    Load Sample
                </button>

                <button
                    type="submit"
                    disabled={loading}
                >
                    {loading ? "Analyzing..." : "Analyze Requirement"}
                </button>

            </div>

        </form>
    );
}

export default RequirementForm;