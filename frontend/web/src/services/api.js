const API_BASE_URL = "http://127.0.0.1:8000";

async function handleResponse(response) {
  const data = await response.json().catch(() => ({}));

  if (!response.ok) {
    const message =
      typeof data.detail === "string" ? data.detail : "Something went wrong.";
    throw new Error(message);
  }

  return data;
}

export async function uploadPdf(file) {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${API_BASE_URL}/api/upload/pdf`, {
    method: "POST",
    body: formData,
  });

  return handleResponse(response);
}

export async function convertPdfToText(savedFilename) {
  const response = await fetch(`${API_BASE_URL}/api/tools/pdf-to-text`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ saved_filename: savedFilename }),
  });

  return handleResponse(response);
}

export function getDownloadUrl(filename) {
  return `${API_BASE_URL}/api/tools/download/${encodeURIComponent(filename)}`;
}

export async function fetchTextFile(filename) {
  const response = await fetch(getDownloadUrl(filename));

  if (!response.ok) {
    throw new Error("Could not load extracted text.");
  }

  return response.text();
}