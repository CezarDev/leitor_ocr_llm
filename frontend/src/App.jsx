import { useState } from 'react'
import axios from 'axios'
import './App.css'

function App() {
  const [file, setFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)
  const [preview, setPreview] = useState(null)

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0]
    if (selectedFile) {
      setFile(selectedFile)
      setError(null)
      setResult(null)
      
      // Criar preview
      const reader = new FileReader()
      reader.onloadend = () => {
        setPreview(reader.result)
      }
      reader.readAsDataURL(selectedFile)
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    
    if (!file) {
      setError('Por favor, selecione um arquivo')
      return
    }

    setLoading(true)
    setError(null)
    setResult(null)

    try {
      const formData = new FormData()
      formData.append('file', file)

      const response = await axios.post('http://localhost:8000/api/process', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      })

      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || err.message || 'Erro ao processar documento')
    } finally {
      setLoading(false)
    }
  }

  const handleReset = () => {
    setFile(null)
    setPreview(null)
    setResult(null)
    setError(null)
  }

  return (
    <div className="app">
      <div className="container">
        <header className="header">
          <h1>📄 Leitor Inteligente de Documentos</h1>
          <p>OCR + LLM para processar Notas Fiscais e Boletos</p>
        </header>

        <div className="content">
          <div className="upload-section">
            <form onSubmit={handleSubmit} className="upload-form">
              <div className="file-input-wrapper">
                <input
                  type="file"
                  id="file-input"
                  accept="image/*"
                  onChange={handleFileChange}
                  className="file-input"
                />
                <label htmlFor="file-input" className="file-label">
                  {file ? file.name : '📎 Selecionar Imagem'}
                </label>
              </div>

              {preview && (
                <div className="preview-container">
                  <img src={preview} alt="Preview" className="preview-image" />
                </div>
              )}

              <div className="button-group">
                <button
                  type="submit"
                  disabled={!file || loading}
                  className="btn btn-primary"
                >
                  {loading ? '⏳ Processando...' : '🚀 Processar Documento'}
                </button>
                
                {(file || result) && (
                  <button
                    type="button"
                    onClick={handleReset}
                    className="btn btn-secondary"
                  >
                    🔄 Novo Documento
                  </button>
                )}
              </div>
            </form>

            {error && (
              <div className="error-message">
                ❌ {error}
              </div>
            )}
          </div>

          {result && (
            <div className="results-section">
              <div className="result-card">
                <h2>📊 Resultados</h2>
                
                <div className="info-badge">
                  <span className="badge-label">Tipo:</span>
                  <span className="badge-value">
                    {result.document_type === 'nota_fiscal' ? '📋 Nota Fiscal' : 
                     result.document_type === 'boleto' ? '💳 Boleto' : 
                     '📄 Documento Genérico'}
                  </span>
                </div>

                {result.summary && (
                  <div className="summary-section">
                    <h3>📝 Resumo</h3>
                    <p>{result.summary}</p>
                  </div>
                )}

                <div className="data-section">
                  <h3>📋 Dados Estruturados</h3>
                  <pre className="json-display">
                    {JSON.stringify(result.structured_data, null, 2)}
                  </pre>
                </div>

                <details className="text-section">
                  <summary>📄 Texto Extraído (OCR)</summary>
                  <pre className="text-display">{result.text}</pre>
                </details>
              </div>
            </div>
          )}
        </div>

        <footer className="footer">
          <p>Desenvolvido com ❤️ usando OCR (Tesseract) + LLM</p>
        </footer>
      </div>
    </div>
  )
}

export default App

