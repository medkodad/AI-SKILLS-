---
name: aspnet-core
description: "Build and fix ASP.NET Core apps with EF Core. Use when editing controllers, Razor views, models, DbContext, migrations or authentication in a .NET project with a .csproj file."
license: MIT
metadata:
  category: "backend"
  docs: "https://learn.microsoft.com/aspnet/core"
  last-reviewed: "2026-12-29"
---

# ASP.NET Core + EF Core

## First
Read the target framework in the `.csproj`. Identify MVC, Razor Pages or Web API and follow it.

## Rules
- Bind to view models or DTOs, not to EF entities (prevents over-posting).
- Use async EF calls; use `AsNoTracking` for read-only queries.
- Avoid N+1 queries: project with `Select` or use `Include`.
- Keep `[ValidateAntiForgeryToken]` on cookie-authenticated form posts.
- Add `[Authorize]` and check resource ownership.
- Review each generated migration before applying it. Ask before any migration that drops data.

## Done when
`dotnet build` and `dotnet test` (if tests exist) succeed.
