# IllusionistArticles — Progress Tracker

## Current Branch: `feat/frontend-setup`

## Completed

### Milestone 1: Project Setup
- [x] `.gitignore`, `.env.example`
- [x] Django project (`backend/config/`) with settings, URLs, WSGI
- [x] `accounts` app — custom User model (UUID, email login, roles)
- [x] `articles` app — Article, Category, Tag, ArticleImage models
- [x] Settings configured: DB, S3/MinIO, CORS, DRF, JWT, WhiteNoise
- [x] `docker-compose.yml` (PostgreSQL, MinIO, backend, frontend)
- [x] `docker-compose.prod.yml` + `nginx/nginx.conf`
- [x] `backend/Dockerfile`
- [x] `requirements.txt` with all Python deps
- [x] Migrations created and applied (SQLite for local dev)
- [x] Superuser created: `admin@example.com` / `admin123`

### Milestone 2: Backend API
- [x] User model + serializers + JWT auth endpoints (`/api/auth/login/`, `refresh/`, `logout/`, `me/`)
- [x] Category & Tag models, serializers, list views
- [x] Article model with Markdown→HTML rendering (mistune + nh3 sanitization)
- [x] Public endpoints: `GET /api/articles/`, `GET /api/articles/{slug}/`, `GET /api/articles/search/?q=`
- [x] Writer endpoints: `MyArticleViewSet` (CRUD + submit for review)
- [x] Admin endpoints: `AdminArticleViewSet` (list + approve/reject)
- [x] Image upload endpoint (`POST /api/my/images/`)
- [x] Django Admin configured for all models
- [x] Pagination, filtering (`django-filter`), ordering
- [x] Full-text search using PostgreSQL `SearchVector`
- [x] Permissions: `IsAdminOrEditor`, `IsAuthor`
- [x] Image validation (5MB max, type check)
- [x] Article filters by category slug and tag slug

### Milestone 3: Frontend Setup
- [x] Next.js 16 project with TypeScript + Tailwind CSS
- [x] TypeScript types (`src/types/index.ts`)
- [x] API client with axios + JWT interceptor + auto-refresh (`src/lib/api.ts`)
- [x] Auth helpers — login, logout, getMe (`src/lib/auth.ts`)
- [x] Layout components — Header (with nav + auth state), Footer
- [x] ArticleCard component (image, category, title, excerpt, author, date)
- [x] Homepage — SSR article card grid with pagination (`src/app/page.tsx`)
- [x] Login page (`src/app/login/page.tsx`)
- [x] `frontend/Dockerfile`
- [x] Build verified — `next build` compiles successfully

---

## Remaining

### Milestone 4: Reader-Facing Pages
- [ ] Article detail page — SSR, render `body_html`, SEO meta tags
- [ ] Category listing page (`/categories`)
- [ ] Category detail page (`/categories/{slug}`) — filtered article grid
- [ ] Tag detail page (`/tags/{slug}`) — filtered article grid
- [ ] Search page (`/search?q=`) with results
- [ ] SEO: dynamic `<title>`, `<meta description>`, Open Graph tags per page
- [ ] JSON-LD structured data (Article schema)

### Milestone 5: Writer Dashboard
- [ ] Dashboard page — list my articles grouped by status
- [ ] New article page — Markdown editor with live preview
- [ ] Image upload in editor (drag & drop, paste)
- [ ] Edit article page (reuse editor)
- [ ] Submit for review button + status indicators
- [ ] Delete draft articles

### Milestone 6: Admin Features
- [ ] Review queue page — list `in_review` articles
- [ ] Article preview + approve/reject actions (with feedback field)
- [ ] Django Admin customization already done in Milestone 2

### Milestone 7: Polish & Deployment
- [ ] Error handling & loading states across all pages
- [ ] Custom 404 and error pages
- [ ] `sitemap.xml` generation (Next.js)
- [ ] `robots.txt`
- [ ] Production Docker config (multi-stage builds, Gunicorn, Nginx)
- [ ] CI pipeline (GitHub Actions: lint, test, build)

---

## How to Resume

1. Open two terminals
2. Terminal 1 — start backend:
   ```bash
   cd backend
   source venv/Scripts/activate   # Windows: venv\Scripts\activate
   python manage.py runserver
   ```
3. Terminal 2 — start frontend:
   ```bash
   cd frontend
   npm run dev
   ```
4. Backend: http://localhost:8000 | Admin: http://localhost:8000/admin/
5. Frontend: http://localhost:3000

**Next task to pick up: Milestone 4, Task 1 — Article detail page (SSR with SEO meta tags)**

---

## Key Files Reference

```
backend/
├── config/settings.py        # All Django settings
├── config/urls.py             # Root URL config
├── accounts/models.py         # Custom User model
├── accounts/views.py          # JWT auth endpoints
├── accounts/permissions.py    # IsAdminOrEditor, IsAuthor
├── articles/models.py         # Article, Category, Tag, ArticleImage
├── articles/serializers.py    # All DRF serializers
├── articles/views.py          # All API views/viewsets
├── articles/urls.py           # API URL routing
├── articles/filters.py        # django-filter config
├── articles/admin.py          # Django Admin config

frontend/
├── src/types/index.ts         # TypeScript interfaces
├── src/lib/api.ts             # Axios instance + JWT interceptor
├── src/lib/auth.ts            # Auth helper functions
├── src/components/Header.tsx  # Site header with nav
├── src/components/Footer.tsx  # Site footer
├── src/components/ArticleCard.tsx  # Reusable article card
├── src/app/layout.tsx         # Root layout
├── src/app/page.tsx           # Homepage (SSR)
├── src/app/login/page.tsx     # Login page
```
