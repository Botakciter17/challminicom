# Docker Deployment Guide

## Quick Start

```bash
./deploy.sh
```

That's it! The script will automatically:
- Check Docker installation
- Create necessary directories
- Build the Docker image
- Start the container
- Display access information

## Manual Deployment

### Build and Run

```bash
# Build the image
docker-compose build

# Start the container
docker-compose up -d

# Check logs
docker-compose logs -f
```

### Stop and Remove

```bash
# Stop the container
docker-compose down

# Stop and remove volumes
docker-compose down -v
```

## Docker Configuration

### Dockerfile

- Base: `python:3.11-slim`
- Exposed Port: `5000`
- Working Directory: `/app`
- Database stored in: `/app/data` (mounted volume)

### docker-compose.yml

- Service: `web`
- Container Name: `kingwebtech_ctf`
- Port Mapping: `5000:5000`
- Volume: `./data:/app/data` (for database persistence)
- Health Check: Enabled (checks every 30s)
- Restart Policy: `unless-stopped`

## Environment Variables

- `FLASK_ENV=production` - Runs in production mode (no debug)
- `PYTHONUNBUFFERED=1` - Ensures real-time logging

## Port Configuration

Default port is `5000`. To change:

```yaml
# In docker-compose.yml
ports:
  - "8080:5000"  # Access via port 8080
```

## Database Persistence

The database is stored in `./data/ctf.db` on the host machine, mounted into the container. This ensures:
- Data persists across container restarts
- Easy database backup/restore
- Database can be reset by deleting `./data/ctf.db`

## Troubleshooting

### Container won't start

```bash
# Check logs
docker-compose logs

# Rebuild without cache
docker-compose build --no-cache
```

### Port already in use

```bash
# Check what's using port 5000
lsof -i :5000

# Or change port in docker-compose.yml
```

### Reset database

```bash
# Stop container
docker-compose down

# Remove database
rm -f data/ctf.db

# Restart
docker-compose up -d
```

## Production Deployment

For production deployment to a server:

```bash
# On server
git clone <repository>
cd web2
./deploy.sh

# Or with custom port
# Edit docker-compose.yml first, then:
docker-compose up -d
```

## Security Notes

⚠️ This is a CTF challenge with intentional vulnerabilities. For deployment:

1. **Use isolated network** - Don't expose directly to internet
2. **Behind reverse proxy** - Use nginx/caddy with rate limiting
3. **CTF platform only** - Deploy within CTF infrastructure
4. **Monitor resources** - Set resource limits in docker-compose.yml
