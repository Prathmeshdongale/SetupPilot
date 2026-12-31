
function ValidationResult({ result }) {

    if (!result) return null;

    return (

        <div className="panel">

            <h2>Validation Report</h2>

            <div className="success">
                <strong>✓ XML is valid</strong>
                <p>{result.message || "Validation completed successfully."}</p>
            </div>

        </div>
    );
}

export default ValidationResult;