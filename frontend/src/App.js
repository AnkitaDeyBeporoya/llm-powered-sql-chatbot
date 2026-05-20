import { useState } from "react";
import axios from "axios";

function App() {

  const [query, setQuery] = useState("");
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);

  const sendQuery = async () => {

    if (!query) return;

    setLoading(true);

    try {

      const res = await axios.post(
        "http://127.0.0.1:8000/chat",
        {
          query: query
        }
      );

      setResponse(res.data);

    } catch (error) {

      console.error(error);

      setResponse({
        error: "Something went wrong"
      });
    }

    setLoading(false);
  };

  return (

    <div style={{
      padding: "40px",
      fontFamily: "Arial"
    }}>

      <h1>LLM PGSQL Chatbot</h1>

      <input
        type="text"
        placeholder="Ask your query..."
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        style={{
          width: "400px",
          padding: "10px",
          marginRight: "10px"
        }}
      />

      <button
        onClick={sendQuery}
        style={{
          padding: "10px 20px"
        }}
      >
        Send
      </button>

      {loading && <p>Loading...</p>}

      {response && (

        <div style={{ marginTop: "30px" }}>

          <h3>Generated SQL:</h3>

          <pre>
            {response.generated_sql}
          </pre>

          <h3>Results:</h3>

          <pre>
            {JSON.stringify(response.results, null, 2)}
          </pre>

        </div>
      )}

    </div>
  );
}

export default App;