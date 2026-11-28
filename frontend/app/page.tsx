'use client'

import { useEffect, useState } from 'react'

export default function Home() {
  const [predictions, setPredictions] = useState<any>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetch('/api/predictions/race/2026/1')
      .then(res => res.json())
      .then(data => {
        setPredictions(data)
        setLoading(false)
      })
      .catch(err => {
        console.error(err)
        setLoading(false)
      })
  }, [])

  if (loading) return <div>Loading race predictions...</div>

  return (
    <div>
      <h2 className="text-3xl font-bold mb-6">Upcoming Race Hub</h2>
      <p className="mb-4 text-gray-400">Season {predictions?.season} – Round {predictions?.round}</p>
      
      <div className="grid gap-4">
        {predictions?.predictions?.map((pred: any) => (
          <div key={pred.driver_id} className="bg-gray-900 p-4 rounded-lg border border-gray-800">
            <div className="flex justify-between items-center">
              <div>
                <h3 className="text-xl font-semibold">{pred.driver_name}</h3>
                <p className="text-sm text-gray-400">Expected position: {pred.expected_position.toFixed(1)}</p>
              </div>
              <div className="text-right">
                <div className="text-f1red font-bold">{(pred.win_probability * 100).toFixed(1)}% Win</div>
                <div className="text-sm">{(pred.podium_probability * 100).toFixed(1)}% Podium</div>
              </div>
            </div>
            <div className="mt-2 h-2 bg-gray-800 rounded">
              <div 
                className="h-full bg-f1red rounded" 
                style={{ width: `${pred.win_probability * 100}%` }}
              />
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
