
function XMLPreview({ xml }) {

    if (!xml) return null;

    function downloadXML() {

        const blob = new Blob(
            [xml],
            { type: "application/xml" }
        );

        const url = URL.createObjectURL(blob);

        const link = document.createElement("a");

        link.href = url;
        link.download = "road_configuration.xml";

        link.click();

        URL.revokeObjectURL(url);
    }

    return (

        <div className="panel">

            <h2>Generated XML</h2>

            <pre className="xml">
                {xml}
            </pre>

            <button onClick={downloadXML}>
                Download XML
            </button>

        </div>
    );
}

export default XMLPreview;