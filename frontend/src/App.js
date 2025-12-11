// frontend/src/App.js

import React from 'react';
// --- CRITICAL CHANGE: Component is now in the same directory as App.js ---
import AnalysisComponent from './AnalysisComponent'; 
// ------------------------------------------------------------------------

import './App.css'; 

function App() {
  return (
   <div className="App">
     <AnalysisComponent />
     </div>
   );
}

export default App;