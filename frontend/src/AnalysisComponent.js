// src/AnalysisComponent.js 
import React, { useState } from 'react';

function AnalysisComponent() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [analysisResult, setAnalysisResult] = useState(null);
  const [error, setError] = useState(null);
  const [processedImageUrl, setProcessedImageUrl] = useState(null); 

  // --- FUNCTION DEFINITIONS (Same as the correct version you provided) ---

  // Handles file selection
  const handleFileChange = (event) => {
    setSelectedFile(event.target.files[0]); 
    setAnalysisResult(null); 
    setError(null);
    setProcessedImageUrl(null);
  };

  // Handles the file upload and API call
  const handleUpload = async () => {
    if (!selectedFile) {
      alert("Please select an image file first.");
      return;
    }

    setIsLoading(true);
    setError(null);
    
    const formData = new FormData();
    formData.append('file', selectedFile); 

    try {
      const response = await fetch('/analyze', {
        method: 'POST',
        body: formData,
      });

      const data = await response.json();

      if (response.ok) {
        const results = data.analysis_results;
        setAnalysisResult(results);

        if (results.processed_image_path) {
            const fullPath = results.processed_image_path;
            
            // CRITICAL FIX: Replace backslashes with forward slashes for URL safety 
            const urlPath = fullPath.replace(/\\/g, '/');
            const filename = urlPath.split('/').pop();
            
            // URL Encode the entire filename
            const encodedFilename = encodeURIComponent(filename);
            
            // Construct the URL with a cache-buster
            const cacheBuster = Date.now();
            const url = `/uploads/${encodedFilename}?t=${cacheBuster}`; 
            
            setProcessedImageUrl(url);
        }

      } else {
        setError(data.error || "An unknown error occurred during analysis.");
        setAnalysisResult(null);
      }
    } catch (e) {
      setError("Network or server connection failed. Check if Flask server is running.");
      setAnalysisResult(null);
    } finally {
      setIsLoading(false);
    }
  };

  // --- END OF FUNCTION DEFINITIONS ---

  // --- RENDERING THE UI ---
  return (
    <div style={{ padding: '20px', maxWidth: '800px', margin: 'auto', fontFamily: 'Arial' }}>
      <h2 style={{ textAlign: 'center' }}>CrewVision AI – AI/ML in Industry 4.0</h2>
      
      {/* 1. File Upload Section */}
      <div style={{ border: '1px solid #ccc', padding: '20px', borderRadius: '5px', textAlign: 'center', marginBottom: '20px' }}>
        <input type="file" onChange={handleFileChange} accept="image/*" /> 
        <button 
          onClick={handleUpload} 
          disabled={isLoading || !selectedFile}
          style={{ marginLeft: '15px', padding: '8px 15px', background: '#007bff', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer' }}
        >
          {isLoading ? 'Analyzing...' : 'Analyze Image'}
        </button>
        {selectedFile && <p style={{marginTop: '10px'}}>Selected: <strong>{selectedFile.name}</strong></p>}
      </div>

      {/* 2. Error Display */}
      {error && (
        <div style={{ padding: '10px', backgroundColor: '#fdd', color: 'red', border: '1px solid red', borderRadius: '4px', marginBottom: '20px' }}>
          🛑 **Analysis Failed:** {error}
        </div>
      )}

      {/* 3. PROCESSED IMAGE DISPLAY (OUTSIDE THE BOX) */}
      {processedImageUrl && (
        <div style={{ marginTop: '20px', marginBottom: '30px', textAlign: 'center' }}>
            <p><strong>Processed Image:</strong></p>
            <img 
                src={processedImageUrl}
                alt="Processed part with defect detection bounding boxes"
                key={processedImageUrl} 
                style={{ width: '100%', maxWidth: '500px', height: 'auto', border: '2px solid #555', borderRadius: '4px' }}
            />
        </div>
      )}

      {/* 4. CORE ANALYSIS RESULTS (THE RED/GREEN BOX) */}
      {analysisResult && (
        <div style={{ 
            border: analysisResult.overall_flag === 'PASS' ? '2px solid green' : '2px solid red', 
            padding: '20px', borderRadius: '5px', 
            backgroundColor: analysisResult.overall_flag === 'PASS' ? '#e6ffe6' : '#ffe6e6',
            marginBottom: '30px' // Added margin to separate from Gemini insights
        }}>
          <h3 style={{ textAlign: 'center' }}>{analysisResult.overall_flag === 'PASS' ? '✅ PASS' : '❌ FAIL'}</h3>
          
          <p><strong>Total Defects:</strong> {analysisResult.defect_count}</p>
          <p><strong>Feedback:</strong> {analysisResult.feedback_text}</p>
          
          <p style={{marginTop: '15px', fontSize: '0.9em', color: '#555'}}>
            {/* *Server Path: <code>{analysisResult.processed_image_path}</code> */}
          </p>
        </div>
      )}
      
      {/* 5. GEMINI AI INSIGHTS (OUTSIDE THE BOX - CHAT STYLE) */}
      {analysisResult && analysisResult.gemini_analysis && (
        <div style={{ 
            marginTop: '30px', 
            padding: '20px', 
            borderRadius: '10px', 
            backgroundColor: '#f5f5f5', 
            border: '1px solid #ddd', 
            textAlign: 'left' 
        }}>
            <h4 style={{ color: '#8A2BE2', borderBottom: '2px solid #8A2BE2', paddingBottom: '5px', marginBottom: '15px' }}>
                🤖 Gemini AI Insights (Analysis Chat)
            </h4>
            
            <p><strong>AI Summary:</strong> {analysisResult.gemini_analysis.ai_summary}</p>
            
            {/* Business Computing Section */}
            <h5 style={{ color: '#009900', marginTop: '15px' }}>📊 Business Computing: Scratches, Effects & Impact</h5>
            <p>{analysisResult.gemini_analysis.business_impact}</p>
            
            <h5 style={{ color: '#dc3545', marginTop: '15px' }}>🚨 Shopfloor Safety & Impact</h5>
            <p><strong>Required Precautions:</strong> {analysisResult.gemini_analysis.required_precautions}</p>
            <p><strong>Shopfloor Impact (Accident Risk):</strong> {analysisResult.gemini_analysis.shopfloor_impact}</p>
            
            <h5 style={{ color: '#28a745', marginTop: '15px' }}>🛠️ Next Steps</h5>
            <p><strong>Further Steps:</strong> {analysisResult.gemini_analysis.further_steps}</p>
        </div>
      )}
    </div>
  );
}

export default AnalysisComponent;