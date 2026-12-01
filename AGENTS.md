# DreamEstate AI implementation guide

## Preserve approved design
Charcoal #1B1917, warm ink #28241F, ivory #F8F4EE, copper #D5A17E, bronze #97512D. Reference is in `reference/`. Maintain animated cinematic storytelling, mouse tilt, scroll reveals, image tours, animated concierge, and a reduced-motion option. All listings and appointments are fictional.

## Progress
- [x] Project structure and reusable React JSX components
- [x] Homepage, animated hero, property cards and scroll reveals
- [x] Property search, basic filters, details, compare, guest wishlist
- [x] 32 fictional property records and shared generated concept artwork
- [x] FastAPI, optional MongoDB storage adapter, authentication, wishlist and booking APIs
- [x] Offline rule-based concierge and optional validated Gemini ranking path
- [x] Image room tour and simplified lazy-loaded 3D architecture model source
- [x] Backend integration test and JSX syntax check
- [ ] Install frontend dependencies and verify npm build and browser behavior
- [ ] Verify MongoDB persistence and live Gemini API
- [ ] Implement remaining requested features: admin, uploads, refresh tokens, persistent conversations, secure per-account wishlist, detailed property filters, guided finder, additional pages and animation refinements
- [ ] Tailwind/shadcn migration if required; maintain CSS theme parity
- [ ] Full E2E tests, security review, production deployment

Use original specification and README for further phases. Do not claim incomplete features as done. Do not publish credentials or personal information.

## Copper & Ivory visual update

- Replaced all existing local `concept-0.jpg` through `concept-9.jpg` and `hero.jpg` assets with the approved demo imagery; no external image URL is needed. Images are illustrative and shared across fictional listings, not actual property photos. Some are 575–764 pixels wide; fullscreen enlargement may still soften them.
- Preserved data IDs, image paths, backend and existing React interactions. The tour now shows living room, skyline lounge, garden terrace and pool deck.
- Rethemed UI and 3D concept model. Reduced excessive photo zoom; motion effects remain.
- Latest design reference: `reference/DreamEstate-AI-Copper-Ivory-Demo.html`. Original specification and earlier reference retained for history.
