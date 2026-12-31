# React preview

The frontend image uses Node 22, npm ci, React, strict TypeScript, Vite and Tailwind CSS. Vite proxies /ready to the internal backend. Open the root page and check the status indicator. The sidebar hides on narrow screens.

Optional PowerShell build from the root with Node 22 installed

```powershell
Set-Location frontend
npm ci
npm run build
Set-Location ..
```

The build runs tsc --noEmit and vite build. Use Compose for the development server so backend DNS resolves.
