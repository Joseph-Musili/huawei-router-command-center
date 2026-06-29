# Feature Matrix

## Implemented in this package
- Responsive React/TypeScript application shell
- User registration and login
- JWT-protected API routes
- PostgreSQL schema and Alembic migration
- Encrypted router passwords
- Multiple router profiles
- Router connectivity test
- Dashboard traffic/signal/system snapshot
- Metrics persistence
- Reboot command
- Wi-Fi enable/disable command
- SMS inbox and send contracts
- Analytics chart
- Alert history API and UI
- Docker Compose deployment
- Nginx reverse proxy
- PWA manifest
- Backend unit test foundation

## Hardware-dependent adapter work
These functions depend on the exact router model and firmware and must be validated against real hardware:
- Huawei password hashing/login variants
- Host/device list XML structures
- 2.4 GHz and 5 GHz independent controls
- Band locking
- APN management
- DHCP reservations
- Port forwarding
- DMZ
- MAC filtering
- Guest Wi-Fi
- Configuration backup and restore
- Firmware update operations

## Production-hardening extensions
- MFA/TOTP
- Fine-grained roles and permissions
- Rate limiting
- WebSocket event streaming
- Scheduled polling worker
- Email/SMS/push notification providers
- Automated alert-rule evaluation
- Audit-event database model
- PostgreSQL backup automation
- Prometheus/OpenTelemetry monitoring
- Browser E2E test suite
- Model compatibility certification
