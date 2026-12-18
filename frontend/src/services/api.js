
const API_URL = process.env.NEXT_PUBLIC_API_URL;

export async function generateSQL(question) {

     console.log("API URL:", `${API_URL}/api/query/`);

    const response = await fetch(`${API_URL}/api/query/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({ question }),
    });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.detail || "Something went wrong.");
    }

    return data;
}
