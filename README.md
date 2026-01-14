# Linkding Proxy

Stats aggregation proxy for Linkding to provide Homepage-compatible API endpoints.

## Usage
```yaml
services:
  linkding-proxy:
    image: ghcr.io/lioncitygaming/linkding-proxy:latest
    container_name: linkding-proxy
    environment:
      - LINKDING_URL=http://linkding:9090
      - LINKDING_TOKEN=your_api_token_here
    ports:
      - "1112:5000"
    restart: unless-stopped
```

## Endpoints

- `GET /stats` - Returns aggregated bookmark statistics
- `GET /recent` - Returns 5 most recent bookmarks
- `GET /health` - Health check endpoint

## Example Response (/stats)
```json
{
  "total": 245,
  "active": 198,
  "archived": 47,
  "tags": 32
}
```

## Example Response (/recent)
```json
{
  "bookmarks": [
    {
      "title": "Example Bookmark",
      "url": "https://example.com",
      "date_added": "2025-01-14T12:00:00Z",
      "tags": ["tech", "tutorial"]
    }
  ],
  "count": 5
}
```

## Getting Your API Token

1. Log into Linkding
2. Go to Settings
3. Copy your API token from the "REST API" section