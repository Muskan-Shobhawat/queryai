const API_URL = process.env.NEXT_PUBLIC_API_URL;

export async function generateSQL(question) {
    const response = await fetch(`${API_URL}/api/query/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({ question }),
    });

    if (response.status === 429) {
        throw new Error(
            "Too many requests. Please wait a minute and try again."
        );
    }

    if (!response.ok) {
        throw new Error(
            "Unable to process your request. Please try again."
        );
    }

    return await response.json();
}