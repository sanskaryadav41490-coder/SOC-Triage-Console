
import { useEffect, useState } from "react";
import "./App.css";

const API = "http://127.0.0.1:8001";

function App() {
  const [alerts, setAlerts] = useState([]);
  const [cases, setCases] = useState([]);
  const [report, setReport] = useState(null);

  const [selectedCase, setSelectedCase] = useState(null);
  const [newVerdict, setNewVerdict] = useState("needs_review");
  const [comment, setComment] = useState("");
  const [closingReason, setClosingReason] = useState("");

  const [activeView, setActiveView] = useState("dashboard");
  const [aiProvider, setAiProvider] = useState("openrouter");
  const [aiApiKey, setAiApiKey] = useState("");
  const [settingsMessage, setSettingsMessage] = useState("");
  const [savingSettings, setSavingSettings] = useState(false);

  const [summary, setSummary] = useState({
    total: 0,
    high: 0,
    medium: 0,
    low: 0
  });

  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [loginError, setLoginError] = useState("");

  const [loadingCase, setLoadingCase] = useState(false);

  async function handleLogin(e) {
    e.preventDefault();
    setLoginError("");

    try {
      const response = await fetch(`${API}/api/auth/login`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          username,
          password
        })
      });

      const data = await response.json();

      if (!response.ok) {
        setLoginError(data.detail || "Login failed");
        return;
      }

      setIsLoggedIn(true);
      setPassword("");
    } catch (error) {
      setLoginError("Cannot connect to server. Please try again.");
      console.error("Login error:", error);
    }
  }

  async function loadData() {
    try {
      const [alertsRes, summaryRes, reportRes, casesRes] =
        await Promise.all([
          fetch(`${API}/api/alerts/`),
          fetch(`${API}/api/alerts/summary`),
          fetch(`${API}/api/reports/daily`),
          fetch(`${API}/api/cases/`)
        ]);

      if (alertsRes.ok) {
        const data = await alertsRes.json();
        setAlerts(data.alerts || []);
      }

      if (summaryRes.ok) {
        const data = await summaryRes.json();
        setSummary(data);
      }

      if (reportRes.ok) {
        const data = await reportRes.json();
        setReport(data);
      }

      if (casesRes.ok) {
        const data = await casesRes.json();
        setCases(data.cases || []);
      }
    } catch (error) {
      console.error("Dashboard loading error:", error);
    }
  }

  useEffect(() => {
    if (isLoggedIn) {
      loadData();
    }
  }, [isLoggedIn]);

  async function openCase(caseId) {
  setLoadingCase(true);

  try {
    const response = await fetch(`${API}/api/cases/${caseId}`);

    const data = await response.json();

    if (!response.ok) {
      throw new Error("Unable to load case details");
    }

    setSelectedCase(data);
    setNewVerdict(data.verdict || "needs_review");
    setComment("");
    setClosingReason("");

  } catch (error) {
    console.error("Case details error:", error);
    alert("Unable to load case details.");
  } finally {
    setLoadingCase(false);
  }
}

  async function updateVerdict() {
  if (!selectedCase) return;

  try {
    const response = await fetch(
      `${API}/api/cases/${selectedCase.case_id}/verdict`,
      {
        method: "PATCH",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          verdict: newVerdict
        })
      }
    );

    const result = await response.json();

    console.log("Verdict Update Response:", result);

    if (!response.ok) {
      throw new Error(result.detail || "Verdict update failed");
    }

    setSelectedCase({
      ...selectedCase,
      verdict: result.verdict
    });

    await loadData();

    alert("Verdict updated successfully!");

  } catch (error) {
    console.error("Verdict update error:", error);
    alert(error.message);
  }
}

  async function addComment() {
    if (!selectedCase || !comment.trim()) {
      alert("Please enter a comment.");
      return;
    }

    try {
      const response = await fetch(
        `${API}/api/cases/${selectedCase.case_id}/comments`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            analyst_name: "Analyst",
            comment: comment
          })
        }
      );

      if (!response.ok) {
        throw new Error("Comment could not be added");
      }

      setComment("");
      await openCase(selectedCase.case_id);
      alert("Comment added successfully!");
    } catch (error) {
      console.error("Comment error:", error);
      alert("Unable to add comment.");
    }
  }

  async function closeCase() {
    if (!selectedCase) return;

    if (!closingReason.trim()) {
      alert("Please enter a closing reason.");
      return;
    }

    try {
      const response = await fetch(
        `${API}/api/cases/${selectedCase.case_id}/close`,
        {
          method: "PATCH",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            closing_reason: closingReason
          })
        }
      );

      if (!response.ok) {
        throw new Error("Case could not be closed");
      }

      setClosingReason("");
      await openCase(selectedCase.case_id);
      await loadData();

      alert("Case closed successfully!");
    } catch (error) {
      console.error("Close case error:", error);
      alert("Unable to close case.");
    }
  }

  function showView(view) {
    setActiveView(view);
    setSelectedCase(null);
    setComment("");
    setClosingReason("");
  }

  function safeTrace(trace) {
    if (typeof trace === "string") {
      try {
        return JSON.stringify(JSON.parse(trace), null, 2);
      } catch {
        return trace;
      }
    }

    return JSON.stringify(trace ?? {}, null, 2);
  }

  if (!isLoggedIn) {
    return (
      <div
        style={{
          minHeight: "100vh",
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
          background: "#0f172a"
        }}
      >
        <form
          onSubmit={handleLogin}
          style={{
            background: "#1e293b",
            padding: "30px",
            borderRadius: "12px",
            width: "320px",
            color: "white"
          }}
        >
          <h2>SOC Triage Console</h2>
          <h3>Analyst Login</h3>

          <input
            type="text"
            placeholder="Username"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            required
            style={{
              width: "100%",
              padding: "10px",
              marginBottom: "15px",
              boxSizing: "border-box"
            }}
          />

          <input
            type="password"
            placeholder="Password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
            style={{
              width: "100%",
              padding: "10px",
              marginBottom: "15px",
              boxSizing: "border-box"
            }}
          />

          {loginError && (
            <p style={{ color: "#f87171" }}>{loginError}</p>
          )}

          <button
            type="submit"
            style={{
              width: "100%",
              padding: "10px",
              background: "#2563eb",
              color: "white",
              border: "none",
              borderRadius: "6px",
              cursor: "pointer"
            }}
          >
            Login
          </button>
        </form>
      </div>
    );
  }
  async function saveAISettings() {
  if (!aiApiKey.trim()) {
    setSettingsMessage("Please enter your API Key.");
    return;
  }

  setSavingSettings(true);
  setSettingsMessage("");

  try {
    const response = await fetch(`${API}/api/settings/ai`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        provider: aiProvider,
        api_key: aiApiKey
      })
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Failed to save settings");
    }

    setSettingsMessage("AI Settings saved successfully!");
    setAiApiKey("");

  } catch (error) {
    setSettingsMessage(error.message);
  } finally {
    setSavingSettings(false);
  }
}
async function investigateAlert(alertId) {
  try {
    const response = await fetch(
      `${API}/api/alerts/${alertId}/investigate`,
      {
        method: "POST"
      }
    );

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Investigation failed");
    }

    const investigation = data.investigation;
    console.log("AI Investigation Result:", data);

    alert(
      `Investigation completed!\nModel: ${investigation.model_name}\nVerdict: ${investigation.verdict}`
    );

  } catch (error) {
    alert("Investigation Error: " + error.message);
  }
}

  return (
    <div className="dashboard">

      <aside className="sidebar">
        <h2>🛡 SOC Console</h2>

        <p
          className={`menu ${activeView === "dashboard" ? "active" : ""}`}
          onClick={() => showView("dashboard")}
        >
          Dashboard
        </p>

        <p
          className={`menu ${activeView === "alerts" ? "active" : ""}`}
          onClick={() => showView("alerts")}
        >
          Security Alerts
        </p>

        <p
          className={`menu ${activeView === "cases" ? "active" : ""}`}
          onClick={() => showView("cases")}
        >
          Cases
        </p>

        <p
          className={`menu ${activeView === "reports" ? "active" : ""}`}
          onClick={() => showView("reports")}
        >
          Reports
        </p>

       <button
  onClick={() => {
    alert("Settings button clicked");
    showView("settings");
  }}
  className={`menu ${activeView === "settings" ? "active" : ""}`}
>
  Settings
</button>
        <div className="sidebar-bottom">
          AI Security Monitoring
        </div>
      </aside>

      <main className="main">
        <p>Current Page: {activeView}</p>

        {activeView === "dashboard" && (
          <>
            <header>
              <div>
                <h1>Security Dashboard</h1>
                <p>Monitor and investigate security incidents</p>
              </div>

              <span className="online">● System Online</span>

              <button
                onClick={() => {
                  setIsLoggedIn(false);
                  setUsername("");
                  setPassword("");
                  setActiveView("dashboard");
                  setSelectedCase(null);
                }}
                style={{
                  padding: "10px 20px",
                  background: "#dc2626",
                  color: "white",
                  border: "none",
                  borderRadius: "6px",
                  cursor: "pointer",
                  marginLeft: "15px"
                }}
              >
                Logout
              </button>
            </header>

            <section className="cards">
              <div className="card">
                <p>Total Alerts</p>
                <h2>{summary.total ?? 0}</h2>
              </div>

              <div className="card red">
                <p>High Severity</p>
                <h2>{summary.high ?? 0}</h2>
              </div>

              <div className="card yellow">
                <p>Medium Severity</p>
                <h2>{summary.medium ?? 0}</h2>
              </div>

              <div className="card green">
                <p>Low Severity</p>
                <h2>{summary.low ?? 0}</h2>
              </div>
            </section>

            <section className="table-section">
              <h2>Recent Security Alerts</h2>

              <div className="table-wrapper">
                <table>
                  <thead>
                    <tr>
                      <th>ID</th>
                      <th>Alert Name</th>
                      <th>Host</th>
                      <th>Severity</th>
                      <th>Status</th>
                    </tr>
                  </thead>

                  <tbody>
                    {alerts.map((alert) => (
                      <tr key={alert.id}>
                        <td>#{alert.id}</td>
                        <td>{alert.title}</td>
                        <td>{alert.host || "N/A"}</td>
                        <td>
                          <span className={`severity ${alert.severity}`}>
                            {alert.severity}
                          </span>
                        </td>
                        <td>{alert.status}</td>
                      </tr>
                    ))}

                    {alerts.length === 0 && (
                      <tr>
                        <td colSpan="5">
                          No alerts found or API not connected.
                        </td>
                      </tr>
                    )}
                  </tbody>
                </table>
              </div>
            </section>
          </>
        )}

        {activeView === "alerts" && (
          <section className="table-section">
            <h2>Security Alerts</h2>

            <div className="table-wrapper">
              <table>
                <thead>
  <tr>
    <th>ID</th>
    <th>Alert Name</th>
    <th>Host</th>
    <th>Severity</th>
    <th>Status</th>
    <th>Action</th>
  </tr>
</thead>

                <tbody>
                  {alerts.map((alert) => (
                    <tr key={alert.id}>
                      <td>#{alert.id}</td>
                      <td>{alert.title}</td>
                      <td>{alert.host || "N/A"}</td>
                      <td>
                        <span className={`severity ${alert.severity}`}>
                          {alert.severity}
                        </span>
                      </td>
                      <td>{alert.status}</td>
                      <td>
  <button onClick={() => investigateAlert(alert.id)}>
    AI Investigate
  </button>
</td>
                    </tr>
                  ))}

                  {alerts.length === 0 && (
                    <tr>
                      <td colSpan="5">No alerts found.</td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>
          </section>
        )}

        {activeView === "cases" && (
          <>
            <section className="table-section">
              <h2>Cases Management</h2>

              <div className="table-wrapper">
                <table>
                  <thead>
                    <tr>
                      <th>Case ID</th>
                      <th>Alert Name</th>
                      <th>Severity</th>
                      <th>Assigned Analyst</th>
                      <th>Verdict</th>
                      <th>Status</th>
                    </tr>
                  </thead>

                  <tbody>
                    {cases.map((caseItem) => (
                      <tr
                        key={caseItem.case_id}
                        onClick={() => openCase(caseItem.case_id)}
                        style={{ cursor: "pointer" }}
                      >
                        <td>#{caseItem.case_id}</td>
                        <td>{caseItem.alert_title}</td>
                        <td>{caseItem.severity}</td>
                        <td>{caseItem.assigned_to || "Unassigned"}</td>
                        <td>{caseItem.verdict}</td>
                        <td>{caseItem.status}</td>
                      </tr>
                    ))}

                    {cases.length === 0 && (
                      <tr>
                        <td colSpan="6">No cases found.</td>
                      </tr>
                    )}
                  </tbody>
                </table>
              </div>
            </section>

            {loadingCase && <p>Loading case details...</p>}

            {selectedCase && (
              <section className="table-section">
                <h2>Case Investigation Details</h2>

                <p>Case ID: #{selectedCase.case_id}</p>
                <p>Alert: {selectedCase.alert_title}</p>
                <p>Severity: {selectedCase.severity}</p>
                <p>Assigned To: {selectedCase.assigned_to || "Unassigned"}</p>
                <p>Verdict: {selectedCase.verdict}</p>
                <p>Status: {selectedCase.status}</p>

                <h3>Update Analyst Verdict</h3>

                <select
                  value={newVerdict}
                  onChange={(e) => setNewVerdict(e.target.value)}
                >
                  <option value="suspicious">Suspicious</option>
                  <option value="benign">Benign</option>
                  <option value="needs_review">Needs Review</option>
                </select>

                <button onClick={updateVerdict}>
                  Update Verdict
                </button>

                <h3>Analyst Comments</h3>

                {selectedCase.comments?.map((item) => (
                  <div
                    key={item.id}
                    style={{
                      padding: "10px",
                      marginBottom: "10px",
                      background: "#243247",
                      borderRadius: "8px"
                    }}
                  >
                    <p>
                      <strong>Analyst:</strong> {item.analyst_name}
                    </p>
                    <p>{item.comment}</p>
                    <small>{item.created_at}</small>
                  </div>
                ))}

                <textarea
                  value={comment}
                  onChange={(e) => setComment(e.target.value)}
                  placeholder="Write your investigation comment here..."
                  rows="4"
                  style={{
                    width: "100%",
                    padding: "10px",
                    borderRadius: "8px",
                    boxSizing: "border-box"
                  }}
                />

                <button onClick={addComment}>
                  Add Comment
                </button>

                <h3>Close Case</h3>

                <textarea
                  value={closingReason}
                  onChange={(e) => setClosingReason(e.target.value)}
                  placeholder="Enter reason for closing this case..."
                  rows="3"
                  style={{
                    width: "100%",
                    padding: "10px",
                    borderRadius: "8px",
                    boxSizing: "border-box"
                  }}
                />

                <button
                  onClick={closeCase}
                  disabled={selectedCase.status === "closed"}
                >
                  {selectedCase.status === "closed"
                    ? "Case Closed"
                    : "Close Case"}
                </button>

                <h3>Investigation Evidence</h3>

                {selectedCase.investigations?.map((item, index) => (
                  <div key={item.id || index}>
                    <p>
                      Model: {item.model_name || item.model || "Local Model"}
                    </p>

                    <p>Status: {item.status}</p>
                    <p>Duration: {item.duration_ms} ms</p>

                    <pre
                      style={{
                        whiteSpace: "pre-wrap",
                        overflowWrap: "anywhere",
                        textAlign: "left",
                        fontSize: "13px",
                        padding: "15px",
                        borderRadius: "8px",
                        background: "#0b1220",
                        maxWidth: "100%"
                      }}
                    >
                      {safeTrace(item.trace)}
                    </pre>
                  </div>
                ))}

                {(!selectedCase.investigations ||
                  selectedCase.investigations.length === 0) && (
                  <p>No investigation evidence available.</p>
                )}
              </section>
            )}
          </>
        )}

        {activeView === "reports" && (
          <section className="table-section report-section">
            <h2>Daily Security Report</h2>

            {report ? (
              <>
                <p>Total Alerts: {report.total_alerts ?? 0}</p>
                <p>High: {report.severity?.high ?? 0}</p>
                <p>Medium: {report.severity?.medium ?? 0}</p>
                <p>Low: {report.severity?.low ?? 0}</p>

                <h3>Case Summary</h3>

                <p>Total Cases: {report.total_cases ?? 0}</p>
                <p>Open Cases: {report.open_cases ?? 0}</p>
                <p>Closed Cases: {report.closed_cases ?? 0}</p>

                <a
                  href={`${API}/api/reports/daily/html`}
                  target="_blank"
                  rel="noreferrer"
                >
                  Open HTML Report
                </a>

                <br />
                <br />

                <a
                  href={`${API}/api/reports/daily/pdf`}
                  target="_blank"
                  rel="noreferrer"
                >
                  Download PDF Report
                </a>
              </>
            ) : (
              <p>Loading report...</p>
            )}
          </section>
        )}
         {activeView === "settings" && (
  <section className="table-section">
    <h2>AI Settings</h2>

    <p>Select AI Provider</p>

    <select
      value={aiProvider}
      onChange={(e) => setAiProvider(e.target.value)}
    >
      <option value="openrouter">OpenRouter</option>
      <option value="nvidia">NVIDIA NIM</option>
    </select>

    <h3>API Configuration</h3>

    <input
      type="password"
      value={aiApiKey}
      onChange={(e) => setAiApiKey(e.target.value)}
      placeholder="Enter your API Key"
    />

    <button
      onClick={saveAISettings}
      disabled={savingSettings}
    >
      {savingSettings ? "Saving..." : "Save Configuration"}
    </button>

    {settingsMessage && (
      <p style={{ marginTop: "15px" }}>
        {settingsMessage}
      </p>
    )}
  </section>
)}
      </main>
    </div>
  );
}

export default App;
