# API Reference

## Base URL

All API requests use the base URL: `https://api.example.com/v1`

For local development, the API runs on **port 3000** at `http://localhost:3000`.

## Authentication

Use Bearer token authentication. Obtain a token from the `/auth/login` endpoint.

```
Authorization: Bearer <token>
```

## Rate Limits

- **Default**: 100 requests per minute per API key
- **Burst**: 20 requests per second
- Exceeding limits returns HTTP 429 with `Retry-After` header.

## Endpoints

### GET /users

List users. Supports pagination via `?page=1&limit=20`.

### POST /projects

Create a project. Required fields: `name`, `owner_id`.

### GET /health

Health check. Returns `{"status": "ok"}` when healthy.
