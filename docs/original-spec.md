# PROJECT: DreamEstate AI — Luxury Real Estate Platform

## 1. Your role

Act as a senior full-stack software engineer, creative frontend developer, award-winning UI/UX designer, animation specialist, AI integration engineer, database architect, QA engineer and DevOps engineer.

Build a complete, production-style, portfolio-ready luxury real estate platform called **DreamEstate AI — Midnight Luxury Edition**.

The website must deliver an exceptional cinematic experience with sophisticated animations, immersive property exploration, functional business features and an intelligent AI property assistant.

Do not create a generic real estate template or a static HTML website.

The final project must be a properly structured React JavaScript application connected to a Python backend and MongoDB database.

## 2. Approved design reference

Use the provided `DreamEstate-AI-Midnight-Animated-Demo.html` as the primary visual and interaction reference.

Inspect the reference file before implementing the frontend.

Preserve its approved color palette, premium atmosphere, animated interactions and overall design direction.

Improve the design quality, responsiveness, typography, visual hierarchy and animation smoothness.

Reimplement the reference using reusable React components. Do not simply embed the HTML demo inside React or an iframe.

If the reference file is unavailable, document that limitation and implement the design specifications below.

## 3. Mandatory technology stack

### Frontend

- React.js
- Vite
- JavaScript and JSX only
- Tailwind CSS
- shadcn/ui configured for JavaScript
- GSAP
- GSAP ScrollTrigger
- Framer Motion
- Lenis smooth scrolling
- Three.js
- React Three Fiber
- React Three Drei
- Lucide React
- React Router
- Axios
- TanStack Query
- Zustand
- React Hook Form
- Zod

### Backend

- Python
- FastAPI
- Uvicorn
- Pydantic
- PyMongo
- REST API architecture
- JWT authentication
- Argon2 password hashing

### Database

- MongoDB
- MongoDB Atlas support
- Local MongoDB support

### Artificial Intelligence

- Gemini API
- Server-side AI integration
- Structured property recommendations
- Conversation history
- Database-grounded responses
- Offline demonstration mode

### Deployment

- Vercel for frontend
- Render for backend
- MongoDB Atlas for production database
- GitHub Actions for continuous integration

### Restrictions

- Do not use TypeScript.
- Do not use Next.js.
- Do not use Supabase.
- Do not use SQLite.
- Do not require dedicated GPU hardware.
- Do not expose AI API keys in frontend code.
- Do not require paid animation libraries.
- Use simulated property inventory and demo booking data.
- Clearly distinguish demonstration functionality from real-world property services.

## 4. Design philosophy

The website should feel like an award-winning luxury digital experience.

Take design inspiration from high-end architectural portfolios, Awwwards websites, Apple product storytelling, premium luxury brands and cinematic real estate presentations.

Do not copy existing brand identities or proprietary designs.

The experience should feel:

- Cinematic.
- Elegant.
- Modern.
- Immersive.
- Sophisticated.
- Interactive.
- Premium.
- Smooth.
- Visually memorable.

Avoid generic dashboard-style layouts, excessive gradients, random colors, unnecessary cards and template-like designs.

Prioritize full-screen imagery, cinematic storytelling, generous spacing and exceptional typography.

## 5. Mandatory color palette

Use the following approved design tokens:

- Primary background: #10162B
- Secondary background: #17213D
- Primary accent: #B7ACFF
- Secondary accent: #7464D6
- Primary light text: #F6F5FC
- Muted text: #A5ADC5
- Subtle border: #303A58
- Light section background: #F6F5FC
- Dark text on light sections: #10162B

Use subtle lavender highlights, soft lighting effects and carefully controlled shadows.

Do not use green and gold as the primary theme.

Implement centralized CSS variables and Tailwind design tokens to make future theme changes easy.

## 6. Typography

Use elegant editorial typography.

Suggested fonts:

- Cormorant Garamond or Playfair Display for luxury headings.
- Manrope or Inter for body text.
- Space Grotesk for statistics and selected technical elements.

Use:

- Oversized hero headlines.
- Responsive typography.
- Elegant letter spacing.
- Animated word reveals.
- Strong typographic hierarchy.
- Comfortable reading sizes.
- Consistent alignment.

Avoid overcrowded sections.

## 7. Advanced animation requirements

Animations are a major requirement, not an optional feature.

Every major page must have thoughtfully designed entrance, interaction and transition animations.

### 7.1 Cinematic loading screen

Create an animated introductory experience featuring:

- DreamEstate logo animation.
- Animated progress indicator.
- Architectural line-drawing effect.
- Typography reveal.
- Smooth curtain transition into the homepage.
- Background image reveal.

Keep the loading sequence short and avoid unnecessarily delaying repeat visitors.

### 7.2 Hero section animations

Implement:

- Full-screen luxury property imagery.
- Cinematic image scaling.
- Smooth image transitions.
- Mouse-follow parallax.
- Layered background movement.
- Animated headline reveals.
- Staggered text animations.
- Floating property information.
- Animated search interface.
- Subtle lighting effects.
- Scroll indicator.
- Smooth hero-to-content transition.

### 7.3 Scroll animations

Use GSAP ScrollTrigger to implement:

- Scroll-triggered section reveals.
- Horizontal property scrolling.
- Pinned storytelling sections.
- Image mask reveals.
- Progressive text reveals.
- Parallax imagery.
- Animated statistics.
- Scroll-linked architectural illustrations.
- Smooth opacity and scale transitions.
- Scroll progress indicator.

### 7.4 Mouse interaction animations

Implement:

- Magnetic desktop buttons.
- Optional custom cursor.
- Mouse-follow highlights.
- 3D property card tilt.
- Interactive image depth effects.
- Animated button borders.
- Smooth hover transitions.
- Animated favorite icons.

Keep the normal cursor available when custom cursor support is disabled.

### 7.5 Page transitions

Use Framer Motion for:

- Route transitions.
- Shared-layout animations.
- Modal transitions.
- Navigation menu animations.
- Filter transitions.
- Property detail transitions.
- Chatbot opening and closing.
- Toast notifications.
- Animated loading skeletons.

### 7.6 Three.js visualization

Create lightweight interactive 3D experiences using React Three Fiber.

Include:

- Interactive architectural house model.
- Orbit camera controls.
- Animated lighting.
- Interactive floor-plan visualization.
- Selectable room highlights.
- Animated architectural wireframes.

Use legally reusable GLB/GLTF models where available.

If suitable assets are unavailable, create a simplified architectural model using Three.js geometry.

Clearly distinguish simplified 3D models from actual property scans.

### 7.7 Animation performance

- Target smooth rendering on capable devices.
- Animate transforms and opacity where practical.
- Avoid unnecessary layout recalculation.
- Lazy-load heavy 3D components.
- Clean up GSAP animations when components unmount.
- Reduce animation complexity on mobile devices.
- Support prefers-reduced-motion.
- Provide a global pause/resume animation option.
- Never allow animations to block navigation or form submission.
- Keep text readable throughout animations.

## 8. Application pages

Create the following pages:

1. Cinematic Homepage
2. Property Explorer
3. Property Details
4. Virtual Property Tours
5. Interactive 3D Floor Plans
6. AI Property Finder
7. Property Comparison
8. Wishlist
9. Consultation Booking
10. Login
11. Registration
12. User Dashboard
13. Booking History
14. User Profile
15. About Us
16. Contact
17. Admin Dashboard
18. Property Management
19. Booking Management
20. Custom 404 Page

All navigation routes must work correctly.

Do not create empty placeholder pages.

## 9. Homepage

Build a cinematic, full-width homepage with the following sections.

### Header

- Animated DreamEstate logo.
- Home.
- Properties.
- Virtual Tours.
- AI Assistant.
- About.
- Contact.
- Wishlist icon.
- Login button.
- Book consultation button.
- Animated mobile navigation menu.

The navigation should transition smoothly between transparent and solid backgrounds during scrolling.

### Hero section

Headline:

**Exceptional Homes. Extraordinary Living.**

Supporting headline:

Discover luxury properties curated for your lifestyle with intelligent AI-powered recommendations.

Include:

- Cinematic luxury property image slideshow.
- Search by location, property type or keyword.
- Explore Properties button.
- Ask AI button.
- Animated property price label.
- Floating property specifications.
- Scroll indicator.
- Property slide navigation.

### Featured properties

Create an animated horizontal property showcase.

Each card contains:

- Property image.
- Property name.
- Location.
- Price.
- Bedrooms.
- Bathrooms.
- Property area.
- Property type.
- Wishlist button.
- View Details button.
- Virtual Tour button.

Add 3D tilt, subtle image zoom, animated labels and smooth transitions.

### Architectural storytelling

Create a pinned scroll section with architectural imagery and text.

As the user scrolls:

- Exterior images transition into interior images.
- Text reveals gradually.
- Architectural details appear.
- Property specifications animate.
- Background imagery moves at different speeds.

### AI-powered discovery

Explain how the AI assistant helps users discover suitable properties.

Include an animated AI orb, preference-selection interface and dynamically changing recommendations.

### Virtual tour experience

Show an immersive property tour preview.

Allow room switching between:

- Living room.
- Bedroom.
- Kitchen.
- Balcony.
- Swimming pool.
- Garden.

Use cinematic transitions between images.

### Statistics section

Use animated number counters representing actual demo dataset statistics.

Do not fabricate customer counts, awards, reviews or business achievements.

### Consultation section

Create an elegant appointment booking form.

### Footer

Include:

- Brand identity.
- Navigation.
- Contact information placeholders clearly identified as demonstration data.
- Newsletter form.
- Social links only where real links exist.
- Privacy and terms links.
- Demo project disclaimer.

## 10. Property explorer

Create a fully functional property discovery experience.

### Categories

- Luxury villas.
- Apartments.
- Penthouses.
- Mansions.
- Beachfront properties.
- Farmhouses.
- Commercial properties.

### Search and filters

Allow filtering by:

- Property name.
- City.
- Property type.
- Price range.
- Bedrooms.
- Bathrooms.
- Property area.
- Swimming pool.
- Parking.
- Furnished status.
- Availability.
- Featured status.

### Sorting

- Price low to high.
- Price high to low.
- Newest listings.
- Property area.
- Recommended properties.

Implement backend filtering and pagination.

Animate property grid changes without unnecessarily reloading the entire page.

Provide meaningful empty states when no properties match.

## 11. Property details page

Each property must have a dedicated page with:

- Large cinematic image gallery.
- Property title.
- Location.
- Price in INR.
- Property description.
- Bedroom and bathroom details.
- Built-up area.
- Amenities.
- Floor-plan visualization.
- Room gallery.
- Property availability.
- Wishlist button.
- Comparison button.
- Virtual tour button.
- Schedule visit button.
- Related properties.
- Ask AI about this property button.

Include animated gallery transitions, image zoom, fullscreen image viewer and scroll-based property storytelling.

Ensure every detail is retrieved from the backend property record.

## 12. Virtual property tours

Create an interactive room exploration experience.

Features:

- Fullscreen property images.
- Animated room transitions.
- Room navigation.
- Interactive hotspots.
- Floor-plan selector.
- Auto-play tour.
- Pause and resume controls.
- Previous and next room controls.
- Keyboard navigation.
- Fullscreen mode.
- Image preloading.

If genuine panoramic images are available, implement a 360-degree viewer.

Otherwise, implement an interactive image-based room tour and label it accurately.

Do not falsely describe a normal image slideshow as a genuine 360-degree property scan.

## 13. AI chatbot — DreamEstate Assistant

Build a real AI-powered chatbot using Gemini API through the FastAPI backend.

The chatbot should act as an intelligent property discovery assistant.

Example questions:

- Find me a villa under ₹2 crore.
- Show me properties in Hyderabad.
- Suggest a property with four bedrooms.
- Compare these two villas.
- Which properties have a swimming pool?
- Find me a furnished apartment.
- Explain the amenities of this property.
- Help me schedule a property visit.

### AI functionality

The assistant must:

- Understand natural-language requests.
- Identify the user's budget.
- Extract preferred location.
- Identify property type.
- Understand bedroom and amenity preferences.
- Retrieve matching property records from MongoDB.
- Recommend relevant listings.
- Explain property specifications.
- Compare properties.
- Maintain conversation context.
- Provide links to matching property details.
- Assist with demo consultation bookings.

### AI chatbot interface

Create:

- Floating animated AI assistant button.
- Rotating lavender AI orb.
- Animated chat opening.
- Smooth message transitions.
- Typing indicator.
- Streaming response display where supported.
- Suggested question chips.
- Property recommendation cards inside chat.
- Expandable chat interface.
- Conversation history.
- Clear conversation option.
- Error and retry states.

### AI reliability

Ground AI responses in actual database records.

Use structured AI outputs where supported.

Validate all recommended property IDs against MongoDB.

Never invent property prices, availability, addresses or amenities.

Do not make guaranteed real estate investment returns or legal claims.

Require user confirmation before creating a booking.

### Offline demonstration mode

When a Gemini API key is unavailable, use intent extraction, search filters and database queries to provide structured recommendations.

The offline mode must support basic property discovery and comparison.

Clearly display whether the assistant is operating in Gemini-powered mode or offline demonstration mode.

Never present rule-based responses as generated by a live LLM.

## 14. AI property finder

Create an interactive guided experience that asks the user:

- Preferred location.
- Budget.
- Property type.
- Number of bedrooms.
- Preferred amenities.
- Lifestyle preferences.
- Purchase timeline.

Generate matching properties using structured database filtering and documented recommendation scoring.

When Gemini is available, use it to explain recommendation results.

Display:

- Matching properties.
- Match explanations.
- Budget compatibility.
- Amenities compatibility.
- Alternative recommendations.

Animate the questionnaire using smooth step transitions.

## 15. Property comparison

Allow users to compare up to three properties.

Compare:

- Price.
- Location.
- Bedrooms.
- Bathrooms.
- Area.
- Property type.
- Amenities.
- Furnished status.
- Availability.

Provide side-by-side comparison cards.

Add an AI-generated comparison explanation grounded in the selected property records.

Allow removing and replacing comparison items.

## 16. Wishlist

Implement:

- Add property to wishlist.
- Remove saved property.
- Animated heart interaction.
- Saved property gallery.
- Persistent wishlist.
- User-specific wishlist storage.

For unauthenticated users, allow temporary local storage.

After login, synchronize the temporary wishlist with the user's account.

## 17. Consultation and property visit booking

Build a functional demonstration booking system.

Features:

- Select a property.
- Select visit or consultation type.
- Choose date.
- Choose available time slot.
- Enter contact information.
- Submit booking.
- Booking confirmation.
- Booking history.
- Booking cancellation.

Prevent duplicate bookings and invalid time selections.

Store bookings in MongoDB.

Clearly indicate that these are demonstration appointments and do not contact actual property owners.

Do not implement real payments in the first version.

## 18. Authentication

Implement:

- Registration.
- Login.
- Logout.
- Current user endpoint.
- Secure password hashing.
- Access tokens.
- Refresh token handling.
- Protected routes.
- Role-based authorization.
- Session expiration.
- Profile editing.

Users must not be able to assign themselves administrator privileges.

Do not hardcode production credentials.

## 19. User dashboard

Create a premium user dashboard consistent with the website theme.

Include:

- Personal profile.
- Saved properties.
- Recently viewed properties.
- Property recommendations.
- Consultation bookings.
- Booking status.
- Previous AI conversations.
- Account settings.

Use subtle animations without sacrificing usability.

## 20. Admin dashboard

Create an administrator interface.

Features:

- Add property.
- Edit property.
- Delete or archive property.
- Upload property images.
- Manage amenities.
- Manage availability.
- Manage featured properties.
- Manage users.
- Review bookings.
- Update booking status.
- View actual application statistics.

Enforce administrator permissions on the backend.

Provide confirmation dialogs for destructive actions.

## 21. Mock property data

Create a realistic and reproducible seed dataset containing at least 30 fictional luxury properties.

Use demonstration cities such as:

- Hyderabad.
- Bengaluru.
- Mumbai.
- Delhi.
- Goa.
- Visakhapatnam.
- Surat.
- Pune.

Include different property types, prices and amenities.

Each property should contain:

- Unique ID.
- Title.
- Slug.
- Description.
- City.
- Fictional address.
- Property category.
- Price.
- Currency.
- Bedrooms.
- Bathrooms.
- Area.
- Amenities.
- Property images.
- Room images.
- Optional floor plan.
- Optional 3D model.
- Featured status.
- Availability.
- Creation timestamp.
- Update timestamp.

Use high-quality legally reusable architectural images or original generated images.

Do not scrape copyrighted listing photographs from real estate companies.

Do not misrepresent fictional properties as real available listings.

Include image attribution documentation where required.

## 22. MongoDB database architecture

Create the following collections:

- users
- properties
- property_images
- amenities
