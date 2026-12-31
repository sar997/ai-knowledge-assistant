import { defineConfig } from "vite"
import tailwindcss from "@tailwindcss/vite"

export default defineConfig({
  plugins: [tailwindcss()],
  server: { proxy: { "/ready": "http://backend:8000" } },
})
