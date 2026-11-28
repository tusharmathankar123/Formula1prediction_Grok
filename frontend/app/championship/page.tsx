'use client'

import { useEffect, useState } from 'react'

export default function Championship() {
  const [data, setData] = useState<any>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetch('/api/championship/2026')
      .then(res => res.json())
      .then(d => {
        setData(d)
        setLoading(false)
      })
      .catch(err => {
        console.error(err)
        setLoading(false)
      })
  }, [])

  if (loading) return <div>Loading championship forecast...</div>
  if (!data) return <div>Failed to load championship data.</div>

  return (
    <div>
      <h2 className="text-3xl font-bold mb-2">Championship Tracker</h2>
      <p className="mb-6 text-gray-400">Season {data.season} · {data.simulations} simulations · {data.model_version}</p>

      <div className="space-y-3">
        {data.projections?.map((p: any, idx: number) => (
          <div key={p.driver_id} className="bg-gray-900 p-4 rounded-lg border border-gray-800 flex items-center justify-between">
            <div className="flex items-center gap-4">
              <span className="text-2xl font-bold text-gray-500 w-8">{idx + 1}</span>
              <div>
                <h3 className="text-lg font-semibold">{p.driver_name}</h3>
                <p className="text-sm text-gray-400">Current: {p.current_points} pts</p>
              </div>
            </div>
            <div className="text-right">
              <div className="text-f1red font-bold">{(p.title_probability * 100).toFixed(1)}% Title</div>
              <div className="text-sm text-gray-400">Projected: {p.projected_final_points}</div>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
