# Notes

- Clock injection keeps tests deterministic—swap to wall-clock only at integration boundaries.
- For multi-instance deployments, replace the dict store with Redis / Dynamo keyed off workspace IDs.

Downstream agents should rotate IDs whenever upstream bearer tokens refresh.
