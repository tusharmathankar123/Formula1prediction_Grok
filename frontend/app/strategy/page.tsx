'use client'

import { useState } from 'react'

export default function Strategy() {
  const [result, setResult] = useState<any>(null)
  const [loading, setLoading] = useState(false)
  const [driverId, setDriverId] = useState('verstappen')
  const [weather, setWeather] = useState('dry')

  const runWhatIf = async () => {
    setLoading(true)
    try {
      const res = await fetch('/api/strategy/what-if', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          season: 2026,
          round: 22,
          driver_id: driverId,
          weather,
          starting_compound: 'medium'
        })
      })
      const data = await res.json()
      setResult(data)
    } catch (e) {
      console.error(e)
    }
    setLoading(false)
  }

  return (
    <div>
      <h2 className="text-3xl font-bold mb-6">Strategy Explorer</h2>

      <div className="bg-gray-900 p-6 rounded-lg border border-gray-800 mb-6 max-w-md">
        <label className="block mb-2 text-sm text-gray-400">Driver</label>
        <select
          value={driverId}
          onChange={e => setDriverId(e.target.value)}
          className="w-full bg-gray-800 border border-gray-700 rounded px-3 py-2 mb-4"
        >
          <option value="verstappen">Max Verstappen</option>
          <option value="norris">Lando Norris</option>
          <option value="leclerc">Charles Leclerc</option>
          <option value="hamilton">Lewis Hamilton</option>
          <option value="piastri">Oscar Piastri</option>
          <option value="antonelli">Kimi Antonelli</option>
        </select>

        <label className="block mb-2 text-sm text-gray-400">Weather</label>
        <select
          value={weather}
          onChange={e => setWeather(e.target.value)}
          className="w-full bg-gray-800 border border-gray-700 rounded px-3 py-2 mb-6"
        >
          <option value="dry">Dry</option>
          <option value="mixed">Mixed</option>
          <option value="wet">Wet</option>
        </select>

        <button
          onClick={runWhatIf}
          disabled={loading}
          className="bg-f1red hover:bg-red-700 text-white font-semibold px-6 py-2 rounded disabled:opacity-50"
        >
          {loading ? 'Running...' : 'Run What-If'}
        </button>
      </div>

      {result && (
        <div className="bg-gray-900 p-6 rounded-lg border border-gray-800">
          <h3 className="text-xl font-semibold mb-2">Recommendation for {result.driver_id}</h3>
          <p className="text-lg text-f1red mb-2">{result.recommended_strategy}</p>
          <p>Expected position gain: <span className="font-bold">{result.expected_position_gain}</span></p>
          <p className="text-sm text-gray-400 mt-2">Pit windows: {result.pit_windows?.join(', ')}</p>
          <p className="text-sm text-gray-500 mt-4">{result.notes}</p>
        </div>
      )}
    </div>
  )
}
