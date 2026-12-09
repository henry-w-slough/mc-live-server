//This is a shared js file for both property htmls, as both are doing functionally the same thing.
//It fetches the data corresponding to the current endpoint and displays it.

const propertiesStatus = document.getElementById("propertiesStatus");
const propertiesData = document.getElementById("propertiesData");

function formatPropertyValue(value) {
    if (value === null || value === undefined) {
        return "Not Provided";
    }

    if (typeof value === "string" && value.trim() === "") {
        return "Not Provided";
    }

    return String(value);
}


async function loadProperties() {
    // Attemping request to get properties
    try {
        const response = await fetch(document.body.dataset.propertiesEndpoint, {
            credentials: "same-origin"
        });

        if (!response.ok) {
            throw new Error(`Properties request failed: ${response.status}`);
        }

        const properties = await response.json();
        if (typeof properties !== "object" || properties === null || Array.isArray(properties)) {
            throw new Error("Properties response was not a JSON object.");
        }

        //Putting json data into better looking rows
        for (const [key, value] of Object.entries(properties)) {
            const row = document.createElement("p");
            row.className = "property-row";

            const propertyKey = document.createElement("strong");
            propertyKey.className = "property-key";
            propertyKey.textContent = key;

            const displayValue = formatPropertyValue(value);
            row.append(propertyKey, document.createTextNode(`: ${displayValue}`));
            propertiesData.append(row);
        }

        //hiding status and showing data
        propertiesData.hidden = false;
        propertiesStatus.hidden = true;
    }
    //fallback
    catch (error) {
        console.error("Could not load properties.", error);
        propertiesStatus.textContent = "Could not load properties. Please try again later.";
        propertiesStatus.hidden = false;
    }
}

loadProperties();