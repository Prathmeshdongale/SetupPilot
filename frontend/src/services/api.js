
const API_URL = "http://localhost:8000";

export async function analyzeRequirement(requirement) {

    const response = await fetch(
        `${API_URL}/analyze`,
        {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                requirement
            })
        }
    );

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.detail || "Analysis failed");
    }

    return data;
}

export async function generateXML(parameters) {

    const response = await fetch(
        `${API_URL}/generate-xml`,
        {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                parameters
            })
        }
    );

    const data = await response.json();

    if (!response.ok) {
        throw new Error(JSON.stringify(data.detail));
    }

    return data;
}