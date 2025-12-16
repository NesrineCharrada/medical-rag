import { useState, useRef } from 'react'
import './App.css'

const API = 'http://localhost:8000'

function App() {
  const [file, setFile] = useState(null)
  const [preview, setPreview] = useState(null)
  const [text, setText] = useState('')
  const [summary, setSummary] = useState('')
  const [loading, setLoading] = useState(false)
  const [tab, setTab] = useState('upload')
  const [msgs, setMsgs] = useState([])
  const [q, setQ] = useState('')
  const [chatLoad, setChatLoad] = useState(false)
  const ref = useRef(null)

  const upload = (e) => { const f = e.target.files[0]; if(f){ setFile(f); setPreview(URL.createObjectURL(f)) }}
  const process = async () => {
    if(!file) return; setLoading(true)
    const fd = new FormData(); fd.append('file', file)
    try { const r = await fetch(API+'/upload', {method:'POST', body:fd}); const d = await r.json(); setText(d.extracted_text); setSummary(d.summary); setTab('results') } catch(e){ console.error(e) }
    setLoading(false)
  }
  const send = async () => {
    if(!q.trim()) return; setMsgs(p => [...p, {role:'user', text:q}]); setQ(''); setChatLoad(true)
    try { const r = await fetch(API+'/chat', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({question:q, history:msgs.slice(-6)})}); const d = await r.json(); setMsgs(p => [...p, {role:'ai', text:d.answer}]) } catch(e){ setMsgs(p => [...p, {role:'ai', text:'Error'}]) }
    setChatLoad(false)
  }
  const reset = () => { setFile(null); setPreview(null); setText(''); setSummary(''); setMsgs([]); setTab('upload') }

  return (
    <div className="app">
      <header>
        <h1>Medical Test Analyzer</h1>
        <p>AI-Powered Blood Test Analysis</p>
      </header>

      <div className="tabs">
        <button className={tab==='upload'?'active':''} onClick={()=>setTab('upload')}>1. Upload</button>
        <button className={tab==='results'?'active':''} onClick={()=>setTab('results')} disabled={!text}>2. Results</button>
        <button className={tab==='chat'?'active':''} onClick={()=>setTab('chat')} disabled={!text}>3. Ask AI</button>
        {file && <button className="new" onClick={reset}>+ New</button>}
      </div>

      <main>
        {tab==='upload' && (
          <div className="upload-box">
            <div className="drop" onClick={()=>ref.current?.click()}>
              {preview ? <img src={preview} alt="Preview"/> : <><span className="icon">📄</span><h3>Click to Upload</h3><p>Medical test image (PNG, JPG)</p></>}
            </div>
            <input ref={ref} type="file" accept="image/*" onChange={upload} hidden/>
            {file && <button className="btn-main" onClick={process} disabled={loading}>{loading ? 'Processing...' : 'Analyze'}</button>}
          </div>
        )}

        {tab==='results' && (
          <div className="results">
            <div className="box"><h3>Extracted Text</h3><pre>{text}</pre></div>
            <div className="box summary"><h3>AI Analysis</h3><div>{summary}</div></div>
          </div>
        )}

        {tab==='chat' && (
          <div className="chat">
            <div className="messages">
              {msgs.length===0 && <p className="hint">Ask questions about the results...</p>}
              {msgs.map((m,i) => <div key={i} className={m.role}>{m.text}</div>)}
              {chatLoad && <div className="ai">Thinking...</div>}
            </div>
            <div className="input-row"><input value={q} onChange={e=>setQ(e.target.value)} onKeyDown={e=>e.key==='Enter'&&send()} placeholder="Type your question..."/><button onClick={send}>Send</button></div>
          </div>
        )}
      </main>

      <footer>Medical Test Analyzer - Local AI powered by Ollama</footer>
    </div>
  )
}
export default App
