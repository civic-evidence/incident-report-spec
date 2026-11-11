# Environmental incident report: specification

Version: 0.1.0-draft

The key words MUST, SHOULD and MAY are to be interpreted as described in RFC 2119.

## 1. Scope

This document defines the public record of a citizen report of an environmental incident, the evidence it refers to and the authorities it was delivered to.

## 2. Separation of public and private data

A report record MUST NOT contain personal data of the reporter. Reporter identity and contact details MUST be kept in a private dossier that is outside the scope of this record.

## 3. Location

`location` MUST be a GeoJSON Point (RFC 7946) in WGS84, coordinates in the order longitude, latitude. Producers SHOULD declare `accuracyMeters` and `source`.

## 4. Evidence

Each evidence item MUST be identified by the SHA-256 hash of its original bytes. `packageHash` MUST be the SHA-256 hash of the canonical evidence package defined by the producer implementation and documented in its verifier. A producer SHOULD obtain an RFC 3161 timestamp over `packageHash`. Public representations MUST strip EXIF metadata from images.

## 5. Jurisdiction and delivery

`jurisdiction.country` MUST be an ISO 3166-1 alpha-2 code. `jurisdiction.lau` SHOULD be the Eurostat Local Administrative Unit code. Each entry of `delivery` MUST reference an authority listed in `jurisdiction.authorities`.

## 6. Profiles

A profile constrains `incident.type` and defines `incident.details`. Profiles MUST NOT redefine core properties. This version defines `urban-trees` and `waste-dumping`.

## 7. Versioning

The specification follows Semantic Versioning. `specVersion` identifies the version a record conforms to.
