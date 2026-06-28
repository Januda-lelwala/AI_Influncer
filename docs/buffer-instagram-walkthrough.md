# Buffer Instagram API Walkthrough

This project now supports a practical Instagram publishing path through Buffer's API. Buffer owns the Instagram connection, while this backend keeps your Buffer API key server-side and creates Buffer posts by API.

## What You Need

1. A Buffer account with your Instagram channel connected.
2. A Buffer API key from Buffer Settings -> API.
3. A public, direct, stable HTTPS media URL if posting an image or video.

Do not put the Buffer API key in frontend code.

## Configure

Copy `.env.example` to `.env` at the project root and set:

```bash
BUFFER_API_KEY=your_buffer_api_key
BUFFER_API_URL=https://api.buffer.com
```

Start the backend:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

## 1. Get Your Buffer Organization

```bash
curl http://localhost:8000/api/v1/integrations/buffer/account
```

Copy the organization `id` from the response.

## 2. Get Instagram Channels

```bash
curl "http://localhost:8000/api/v1/integrations/buffer/instagram-channels?organization_id=YOUR_ORG_ID"
```

Copy the Instagram channel `id`.

## 3. Create an Instagram Draft

```bash
curl -X POST http://localhost:8000/api/v1/integrations/buffer/posts \
  -H "Content-Type: application/json" \
  -d '{
    "channel_id": "YOUR_INSTAGRAM_CHANNEL_ID",
    "text": "Draft caption from my AI influencer backend",
    "save_to_draft": true,
    "mode": "addToQueue"
  }'
```

## 4. Queue an Image Post

The image URL must be public, direct, HTTPS, and stable.

```bash
curl -X POST http://localhost:8000/api/v1/integrations/buffer/posts \
  -H "Content-Type: application/json" \
  -d '{
    "channel_id": "YOUR_INSTAGRAM_CHANNEL_ID",
    "text": "Caption for the generated image",
    "mode": "addToQueue",
    "assets": [
      {
        "type": "image",
        "url": "https://your-public-cdn.example.com/generated-image.jpg",
        "alt_text": "AI-generated fashion portrait"
      }
    ],
    "instagram_post_type": "post"
  }'
```

## 5. Schedule for an Exact Time

Use UTC ISO 8601 for `due_at`.

```bash
curl -X POST http://localhost:8000/api/v1/integrations/buffer/posts \
  -H "Content-Type: application/json" \
  -d '{
    "channel_id": "YOUR_INSTAGRAM_CHANNEL_ID",
    "text": "Scheduled caption",
    "mode": "customScheduled",
    "due_at": "2026-07-01T10:30:00Z",
    "assets": [
      {
        "type": "image",
        "url": "https://your-public-cdn.example.com/generated-image.jpg"
      }
    ]
  }'
```

## 6. Post Immediately

```bash
curl -X POST http://localhost:8000/api/v1/integrations/buffer/posts \
  -H "Content-Type: application/json" \
  -d '{
    "channel_id": "YOUR_INSTAGRAM_CHANNEL_ID",
    "text": "Posting now through Buffer",
    "mode": "shareNow"
  }'
```

## 7. Save a Content Idea in Buffer

```bash
curl -X POST http://localhost:8000/api/v1/integrations/buffer/ideas \
  -H "Content-Type: application/json" \
  -d '{
    "organization_id": "YOUR_ORG_ID",
    "title": "AI influencer post idea",
    "text": "A carousel about styling one outfit three ways.",
    "ai_assisted": true,
    "services": ["instagram"]
  }'
```

## Notes

- Buffer's API is rate limited. Keep generation and retry loops in workers.
- For scheduled media posts, avoid expiring signed URLs because Buffer fetches the media when the post publishes.
- This integration is best for your own Buffer account. For a multi-user SaaS, implement Buffer OAuth with PKCE and store encrypted Buffer access tokens per user.
