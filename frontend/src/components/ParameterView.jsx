
function ParameterView({ parameters, setParameters }) {

    if (!parameters) return null;

    const fields = [
        ["project_name", "Project Name"],
        ["road_type", "Road Type"],
        ["number_of_lanes", "Number of Lanes"],
        ["carriageway_width", "Carriageway Width"],
        ["shoulder_left", "Left Shoulder"],
        ["shoulder_right", "Right Shoulder"]
    ];

    function updateField(key, value) {

        setParameters(prev => ({
            ...prev,
            [key]: value
        }));
    }

    return (

        <div className="panel">

            <h2>Extracted Parameters</h2>

            {fields.map(([key, label]) => (

                <div className="field" key={key}>

                    <label>{label}</label>

                    {key === "road_type" ? (

                        <select
                            value={parameters[key] ?? ""}
                            onChange={e =>
                                updateField(key, e.target.value || null)
                            }
                        >
                            <option value="">Select road type</option>
                            <option value="Flexible">Flexible</option>
                            <option value="Rigid">Rigid</option>
                        </select>

                    ) : (

                        <input
                            type={
                                typeof parameters[key] === "number"
                                    ? "number"
                                    : "text"
                            }
                            step="any"
                            value={parameters[key] ?? ""}
                            onChange={e => {

                                const value = e.target.value;

                                updateField(
                                    key,
                                    value === ""
                                        ? null
                                        : typeof parameters[key] === "number"
                                            ? Number(value)
                                            : value
                                );
                            }}
                        />

                    )}

                </div>

            ))}

        </div>
    );
}

export default ParameterView;