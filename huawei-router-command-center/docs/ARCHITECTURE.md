# Architecture

## Data flow
1. Browser authenticates with FastAPI.
2. FastAPI stores encrypted router credentials in PostgreSQL.
3. FastAPI logs into the selected router over the local network.
4. The Huawei adapter normalizes XML responses into typed JSON.
5. The frontend refreshes dashboard data through REST. A WebSocket extension point is provided for future push updates.
6. Historical measurements are stored in PostgreSQL for analytics and alert evaluation.

## Core bounded areas
- Identity and access
- Router profiles
- Huawei protocol adapter
- Monitoring snapshots
- Router controls
- SMS
- Alerts
- Analytics
- Audit events

## Multi-router support
Every router-owned record includes `router_profile_id`. Users can only access their own profiles.

## Compatibility strategy
Do not scatter Huawei endpoint paths through the application. Implement model differences in the router adapter and expose stable internal methods such as `get_snapshot()`, `reboot()`, and `set_wifi_enabled()`.
