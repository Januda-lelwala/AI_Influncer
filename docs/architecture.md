# Backend Architecture

## System Shape

The backend is a separate FastAPI service. HTTP requests validate authentication and ownership, persist state, and enqueue work. Long-running generation, scheduling, publishing, retries, and analytics jobs run in Celery workers backed by Redis.

Object storage keeps generated images and videos outside PostgreSQL. PostgreSQL stores only URLs, storage keys, metadata, lifecycle status, errors, and audit records.

## Folder Structure

```text
backend/app
  api/                         API router composition
  core/                        config, security, rate limiting
  db/                          SQLAlchemy base and sessions
  migrations/                  Alembic migrations
  models/                      PostgreSQL ORM models
  auth/                        login, JWT/session handling, current user
  users/                       user profile and ownership helpers
  agents/                      influencer agent CRUD and settings
  posts/                       post drafts, approval, scheduling, publishing requests
  media/                       generated media metadata
  scheduler/                   due-post discovery and scheduler API
  workers/                     Celery application and background jobs
  integrations/instagram/      OAuth, Graph API client, publisher
  integrations/buffer/         Buffer GraphQL API client and Instagram publishing adapter
  llm/                         provider clients, prompts, safety, workflows
  storage/                     S3-compatible object storage clients
  audit/                       append-only audit log queries and writers
```

## Database Schema

Core tables:

- `users`: account identity, password hash, active status.
- `agents`: user-owned AI influencer profiles, niche, personality, brand guidelines, auto-post setting.
- `instagram_accounts`: user-owned Instagram Business or Creator accounts with encrypted access tokens.
- `posts`: generated post drafts and lifecycle state.
- `media_assets`: generated images or videos stored in object storage with public URLs and metadata.
- `audit_logs`: append-only record of sensitive and publishing actions.

`posts.status` lifecycle:

- `draft`
- `approved`
- `scheduled`
- `publishing`
- `published`
- `failed`

Additional production tables to add as implementation deepens:

- `oauth_states` for CSRF-safe OAuth handshakes.
- `post_revisions` for edited captions, prompts, and approval history.
- `publishing_attempts` for retries, Graph API responses, and failure classification.
- `instagram_metrics` for reach, likes, comments, saves, and impressions.

## REST Endpoints

Authentication and users:

- `POST /api/v1/auth/login`
- `GET /api/v1/users/me`

Agents:

- `POST /api/v1/agents`
- `GET /api/v1/agents`
- `GET /api/v1/agents/{agent_id}`
- `PATCH /api/v1/agents/{agent_id}`
- `DELETE /api/v1/agents/{agent_id}`

Instagram integration:

- `GET /api/v1/integrations/instagram/oauth/start`
- `GET /api/v1/integrations/instagram/oauth/callback`
- `GET /api/v1/integrations/instagram/accounts`
- `DELETE /api/v1/integrations/instagram/accounts/{account_id}`

Buffer integration:

- `GET /api/v1/integrations/buffer/account`
- `GET /api/v1/integrations/buffer/channels?organization_id=...`
- `GET /api/v1/integrations/buffer/instagram-channels?organization_id=...`
- `POST /api/v1/integrations/buffer/posts`
- `POST /api/v1/integrations/buffer/ideas`

Posts:

- `POST /api/v1/posts/generate` queues draft generation.
- `GET /api/v1/posts` lists drafts, scheduled posts, and history.
- `GET /api/v1/posts/{post_id}` returns one post with media and status.
- `PATCH /api/v1/posts/{post_id}` edits caption, prompt, or schedule metadata.
- `POST /api/v1/posts/{post_id}/approve` marks a draft approved.
- `POST /api/v1/posts/{post_id}/reject` records rejection.
- `POST /api/v1/posts/{post_id}/schedule` schedules an approved post.
- `POST /api/v1/posts/{post_id}/publish` queues immediate publishing.

Media, scheduler, audit:

- `GET /api/v1/media/{media_id}`
- `GET /api/v1/scheduler/due-posts`
- `GET /api/v1/audit`

## Worker Jobs

- `content.generate_post_draft(post_id)`: run the LLM workflow, generate image, upload media, persist draft.
- `scheduler.enqueue_due_posts()`: find due scheduled posts and enqueue publishing jobs.
- `publishing.publish_instagram_post(post_id)`: publish approved content through Instagram Graph API.
- `publishing.publish_buffer_instagram_post(...)`: create an Instagram post through a connected Buffer channel.
- `analytics.fetch_instagram_metrics(post_id)`: refresh metrics for published Instagram media.

## Agent Workflow

1. Load agent personality, niche, brand guidelines, and user constraints.
2. Generate content ideas.
3. Write caption candidates.
4. Create image prompt.
5. Generate image through configured image provider.
6. Upload generated media to S3-compatible storage.
7. Run safety and brand/personality consistency checks.
8. Save final post draft, generated media metadata, and audit events.

## Instagram Publishing Flow

1. Worker loads the approved post and validates user ownership.
2. Worker confirms the Instagram account token exists and decrypts it server-side.
3. Worker verifies the media asset has a public URL accessible by Meta.
4. Worker changes post status to `publishing`.
5. Worker creates an Instagram media container through the Graph API.
6. Worker publishes the media container.
7. Worker stores the returned Instagram media ID.
8. Worker changes status to `published`.
9. On failure, worker records the error, increments retry metadata, and sets status to `failed` when retries are exhausted.

HTTP handlers never expose Instagram tokens to the frontend and never perform publishing inline.

## Buffer Publishing Flow

For personal automation, Buffer can be used as the publishing adapter:

1. User connects Instagram inside Buffer.
2. Backend stores `BUFFER_API_KEY` only in server-side environment variables.
3. Backend calls Buffer GraphQL to list organizations and Instagram channels.
4. Backend creates a draft, queue item, scheduled post, or share-now post with `createPost`.
5. Generated media URLs must be public, direct, stable HTTPS URLs.
6. Buffer publishes to Instagram using its connected channel.

Use Buffer OAuth with PKCE and encrypted access-token storage before turning this into a multi-user SaaS.

## Security Requirements

- Encrypt OAuth tokens at rest.
- Validate user ownership before every read or write.
- Rate-limit public routes with Redis-backed middleware.
- Log approvals, schedule changes, publishing attempts, failures, and token changes.
- Keep Instagram tokens server-side only.
