async function loginUser(email, password) {
  const formData = new URLSearchParams();
  formData.append("username", email);
  formData.append("password", password);

  const res = await fetch(`${API_BASE_URL}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: formData,
  });

  if (!res.ok) {
    alert("Login failed!");
    return;
  }

  const data = await res.json();
  setAuthToken(data.access_token);
  loadDocuments();
}

async function loadDocuments() {
  try {
    const res = await apiFetch("/documents");
    const documents = await res.json();
    console.log("Documents fetched:", documents);
  } catch (err) {
    console.error("Failed to load documents", err);
  }
}

async function createDocument(docPayload) {
  const res = await apiFetch("/documents", {
    method: "POST",
    body: JSON.stringify(docPayload),
  });

  if (res.ok) {
    loadDocuments();
  }
}
