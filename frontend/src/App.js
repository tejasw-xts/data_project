import { BrowserRouter as Router, Routes, Route, Navigate } from "react-router-dom";
import Leads from "./components/Leads";

function App() {
  return (
    <Router>
      <Routes>
        {/* Default route → directly Leads */}
        <Route path="/" element={<Navigate to="/leads" />} />
        <Route path="/leads" element={<Leads />} />
      </Routes>
    </Router>
  );
}

export default App;
