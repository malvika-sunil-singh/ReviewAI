
const API_BASE_URL = "http://127.0.0.1:8000/api";

export async function api(path, body) {
    const response = await fetch(
        `${API_BASE_URL}/${path}`,
        body === undefined
            ? {}
            : {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(body)
            }
    );

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.detail || "Request failed");
    }

    return data;
}
