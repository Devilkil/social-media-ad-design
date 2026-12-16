# Security

Please report security problems privately through [GitHub's reporting form](https://github.com/Devilkil/social-media-ad-design-skill/security/advisories/new), not in a public issue. Fixes go into the latest version.

## What the skill can do on your computer

- The scripts read and write files in your job folder, `~/.social-media-ad-design/` and an image cache.
- Some scripts download public pages, images and web fonts. [docs/scripts.md](docs/scripts.md) says which.
- `capture_server.py` listens only on your own computer (127.0.0.1), and only while you run it.
- Optional access tokens are read from environment variables and never saved.

The skill's instructions tell the agent never to type your passwords or get around logins.
