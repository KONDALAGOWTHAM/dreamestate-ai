# DreamEstate AI — Copper & Ivory Edition

> Repository upload is in progress. Currently only documentation is committed; the complete React/FastAPI source and local images must be uploaded from the Copper & Ivory project archive before deployment.

An animated React/JavaScript real-estate MVP reimplemented from the approved Copper & Ivory preview. All 32 properties are fictional concepts; photographs are reused concept artwork from the approved generated design. The image tour is not a real panoramic scan. Appointments are simulations only.

## Run locally (Windows / VS Code)

Extract the project and open the `DreamEstate-AI` directory in VS Code. Open two terminals.

**Terminal 1: backend**

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --port 8000
```

Open http://localhost:8000/docs for Swagger. By default the API uses temporary in-memory data (accounts, bookings and server-side wishlists reset when restarted). It does not require MongoDB or Gemini for a demonstration.

**Terminal 2: frontend** (from project root)

```powershell
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. Node 22 is recommended. Vite proxies local API calls. The frontend can also run in a browser-only inventory demo if the backend is down; sign-in and bookings require the API.

## Enable MongoDB

Set backend environment variables before starting Uvicorn (PowerShell):

```powershell
$env:MONGODB_URI = 'mongodb://localhost:27017'
$env:MONGODB_DATABASE = 'dreamestate'
$env:JWT_SECRET = (python -c "import secrets; print(secrets.token_urlsafe(48))")
```

Keep a stable JWT secret outside Git for persistent deployments. Atlas URIs work with proper network access and credentials. The application checks connectivity and seeds properties using upserts. Configure MongoDB credentials securely. Never commit a populated environment file. `.env.example` documents variables; the application reads the process environment (it does not automatically load `.env`).

## AI concierge

Without API credentials, the backend uses deterministic matching and displays `offline-rules`. The browser-only fallback displays `browser-demo`. Set `GEMINI_API_KEY` and `GEMINI_MODEL` in the backend environment to enable Gemini candidate ranking. Use a supported model identifier from your own Gemini account (without a `models/` prefix). Returned IDs are restricted to existing candidates; the backend formats property facts itself. No external booking actions. Live Gemini requests have not been tested here.

## Deploy

1. Push this entire source folder to a GitHub repository, not just the reference HTML.
2. Render: deploy the backend using `render.yaml` or configure root `backend`, Python runtime, `pip install -r requirements.txt`, and `uvicorn app.main:app --host 0.0.0.0 --port $PORT`. Set secret environment variables and MongoDB URI. In-memory mode is for demos only.
3. Vercel: import repository, root `frontend`, framework Vite, install `npm install`, build `npm run build`, output `dist`. Set `VITE_API_BASE_URL=https://YOUR-BACKEND-HOST/api/v1`. Set backend `FRONTEND_URL` to the actual Vercel origin; redeploy as required.
4. Verify API `/health`, frontend navigation, signup, booking and AI mode before sharing a live URL.

## Validation and limitations

- Backend integration test: passed locally (`python -m pytest -q`, 1 test covering an end-to-end API workflow).
- JavaScript/JSX parsed successfully using the installed TypeScript parser only; this is a syntax check, not a Vite build. Application source is JavaScript, not TypeScript.
- npm registry DNS unavailable in the authoring environment. Dependencies could not be installed; Vite build and React browser tests remain unverified. No package lockfile is included; generate and commit it after a successful install.
- MongoDB and Gemini live connections are not tested. API falls back to an in-memory store only when MongoDB URI is absent.
- This is an MVP, not the complete requested production platform. Uses extracted custom CSS design tokens, not Tailwind/shadcn. GSAP, Lenis, Framer Motion and lazy React Three Fiber are wired into the React source. Some advanced animations and full route transitions are still pending.
- No refresh tokens, server-side chat history, user-specific recent views, full account isolation for local wishlist, admin UI, property editing/uploads, guided AI questionnaire, full accessibility audit, rate limiting or production security hardening. Do not use real customer details. No actual deployment performed.
- The approved reference HTML in `reference/` is included only as a design reference; the application is implemented in React JSX, not embedded HTML. `docs/original-spec.md` preserves the supplied request, which ended during the database collection list.

## Copper & Ivory visual update

- Replaced all existing local `concept-0.jpg` through `concept-9.jpg` and `hero.jpg` assets with the approved demo imagery; no external image URL is needed. Images are illustrative and shared across fictional listings, not actual property photos. Some are 575–764 pixels wide; fullscreen enlargement may still soften them.
- Preserved data IDs, image paths, backend and existing React interactions. The tour now shows living room, skyline lounge, garden terrace and pool deck.
- Rethemed UI and 3D concept model. Reduced excessive photo zoom; motion effects remain.
- Latest design reference: `reference/DreamEstate-AI-Copper-Ivory-Demo.html`. Original specification and earlier reference retained for history.
