import React, { useEffect, useState } from "react";

function App() {
  const [advisor, setAdvisor] = useState(null);

  useEffect(() => {
    fetch("http://localhost:5050/ai_advisor/weekly_report?client_id=101")
      .then(res => res.json())
      .then(setAdvisor);
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h1>Omar Consulting Management System</h1>
      <h2>AI Advisor - Mr. Kafu</h2>
      {advisor ? (
        <ul>
          {advisor.recommendations.map((rec, i) => (
            <li key={i}>{rec}</li>
          ))}
        </ul>
      ) : (
        <p>Loading recommendations...</p>
      )}
    </div>
  );
}

export default App;
