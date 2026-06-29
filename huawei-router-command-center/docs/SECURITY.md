# Security Guide

- Use HTTPS in production.
- Run the backend on the same trusted LAN as the router, or connect through WireGuard/Tailscale.
- Never publish the router admin port to the internet.
- Replace all example secrets.
- Store the Fernet key outside source control.
- Restrict CORS origins.
- Use an external reverse proxy with TLS and rate limiting.
- Back up PostgreSQL securely.
- Review router firmware and disable unused remote-management services.
- Add MFA before exposing the application beyond a trusted network.
- Add per-action audit logging for destructive operations.
- Rotate credentials and JWT signing secrets regularly.
