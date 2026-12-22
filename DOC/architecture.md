# Architecture

## Scope

A Python starter that validates finite pH, turbidity, and conductivity values against caller-specified ranges. It is not a certified instrument or a determination of water safety.

## Design

The starter keeps domain logic in a small library and exposes a deterministic command-line example. Inputs and validation are explicit; no external service or credential is required.

## Production considerations

Before adapting this prototype for production, define persistence, authentication, observability, operational limits, threat model, and integration tests for the target environment.
