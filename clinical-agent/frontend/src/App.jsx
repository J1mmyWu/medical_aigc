import { useState } from 'react'

function App() {

  const [file, setFile] = useState(null)
  const [result, setResult] = useState(null)

  const handleUpload = async () => {

    const formData = new FormData()
    formData.append('file', file)

    const response = await fetch('http://localhost:8000/upload', {
      method: 'POST',
      body: formData
    })

    const data = await response.json()
    setResult(data)
  }

  return (
    <div className="p-10">

      <h1 className="text-3xl font-bold mb-6">
        临床科研数据整理 Agent
      </h1>

      <input
        type="file"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button
        className="bg-blue-500 text-white px-4 py-2 rounded ml-4"
        onClick={handleUpload}
      >
        上传分析
      </button>

      {
        result && (
          <div className="mt-10">

            <h2 className="text-xl font-bold">分析结果</h2>

            <pre>
              {JSON.stringify(result, null, 2)}
            </pre>

          </div>
        )
      }

    </div>
  )
}

export default App