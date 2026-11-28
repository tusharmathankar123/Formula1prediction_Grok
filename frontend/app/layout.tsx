import './globals.css'
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'F1 Prediction Engine',
  description: 'Formula 1 race probabilities, championship forecasts, and strategy analysis',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-f1dark text-white">
        <header className="border-b border-gray-800 p-4">
          <div className="max-w-7xl mx-auto flex items-center justify-between">
            <h1 className="text-2xl font-bold text-f1red">F1 Prediction Engine</h1>
            <nav className="space-x-6">
              <a href="/" className="hover:text-f1red">Race Hub</a>
              <a href="/championship" className="hover:text-f1red">Championship</a>
              <a href="/strategy" className="hover:text-f1red">Strategy</a>
            </nav>
          </div>
        </header>
        <main className="max-w-7xl mx-auto p-6">
          {children}
        </main>
      </body>
    </html>
  )
}
