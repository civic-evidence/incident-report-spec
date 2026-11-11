# Mapping to Open311 GeoReport v2

| Incident report | Open311 service request |
|---|---|
| `profile` + `incident.type` | `service_code` |
| `location.coordinates[1]`, `[0]` | `lat`, `long` |
| `incident.description` | `description` |
| `createdAt` | `requested_datetime` |
| `id` | `service_request_id` (or attribute) |
| `evidence.items` | `media_url` of the first public, EXIF-stripped image |

Fields without an Open311 equivalent are sent as service attributes.
