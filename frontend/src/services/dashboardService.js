export async function getDashboard() {
  const response = await fetch('/api/dev-platform-dashboard');

  if (!response.ok) {
    throw new Error(`Dashboard request failed with HTTP ${response.status}`);
  }

  const payload = await response.json();
  return payload.response_body;
}
