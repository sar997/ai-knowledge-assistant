import { useEffect, useState } from "react"
import { createRoot } from "react-dom/client"
import "./style.css"

function Status() {
  const [state, setState] = useState("Checking services")
  useEffect(() => {
    const refresh = async () => {
      try {
        const response = await fetch("/ready", { signal: AbortSignal.timeout(8000) })
        setState(response.ok && (await response.json()).status === "ready"
          ? "Services ready" : "Services unavailable")
      } catch { setState("Services unavailable") }
    }
    void refresh()
    const timer = setInterval(refresh, 15000)
    return () => clearInterval(timer)
  }, [])
  return <span role="status" className="flex items-center gap-2 text-xs">
    <span className={`size-2 rounded-full ${state === "Services ready" ? "bg-emerald-600" : "bg-amber-500"}`} />{state}
  </span>
}

function App() {
  return <div className="flex min-h-dvh">
    <aside className="hidden w-64 bg-[#eeefe9] p-6 md:block">
      <strong className="font-serif text-3xl">Atlas</strong>
      <h2 className="mt-12 text-sm font-semibold">Conversations</h2>
      <p className="mt-3 text-sm opacity-70">No conversations yet</p>
    </aside>
    <main className="flex flex-1 flex-col">
      <header className="flex items-center justify-between gap-4 border-b border-black/10 px-5 py-5 text-sm">
        <span>Knowledge Assistant</span><Status />
      </header>
      <section className="m-auto w-full max-w-3xl px-5 py-12 text-center">
        <svg className="mx-auto mb-6 size-14" viewBox="0 0 56 56" aria-hidden="true">
          {[0,45,90,135].map(angle => <ellipse key={angle} cx="28" cy="28" rx="11" ry="26"
            transform={`rotate(${angle} 28 28)`} fill="none" stroke="currentColor" strokeWidth="2" />)}
        </svg>
        <h1 className="font-serif text-4xl sm:text-5xl">Ask your documents</h1>
        <p className="mt-4 text-sm opacity-75">Preview only. Uploads and answers are coming in a later release.</p>
        <div className="mt-9 rounded-3xl border border-black/15 bg-white p-4 text-left shadow-sm">
          <textarea disabled aria-label="Question" placeholder="Ask a question…" className="w-full resize-none" />
          <div className="flex items-center justify-between text-sm">
            <button disabled className="rounded-full border border-black/15 px-3 py-2 opacity-60">＋ Attach</button>
            <button disabled aria-label="Send" className="size-10 rounded-full bg-[#30584b] text-xl text-white opacity-50">↑</button>
          </div>
        </div>
      </section>
    </main>
  </div>
}

createRoot(document.getElementById("root")!).render(<App />)
