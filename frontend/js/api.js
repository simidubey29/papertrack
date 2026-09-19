function getAuthToken() {
  return localStorage.getItem("papertrack_token");
}

function setAuthToken(token) {
  localStorage.setItem("papertrack_token", token);
}

async function apiFetch(endpoint, options = {}) {
  const token = getAuthToken();
  const headers = {
    "Content-Type": "application/json",
    ...(options.headers || {}),
  };

  if (token) {
    headers["Authorization"] = `Bearer ${token}`;
  }

  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers,
  });

  if (response.status === 401) {
    localStorage.removeItem("papertrack_token");
    alert("Session expired. Please login again.");
    window.location.reload();
    throw new Error("Unauthorized");
  }

  return response;
}
