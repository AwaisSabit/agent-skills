# Observability: monitoring, logging, alerting

- **Health endpoints:** every service exposes a health check that
  answers whether it can serve traffic, not only whether the
  process is alive. A health check that always returns success is
  worse than none — it hides a dead database behind a green light.
- **Metrics:** track the numbers that say whether users are
  getting what they need — request rate, error rate, latency, and
  saturation of the resources the service depends on. Record the
  normal range, so an alert can tell normal from bad.
- **Logs:** one line per event, with a timestamp, a level, and a
  request or trace ID that follows the request across services.
  Logs carry no secrets and no personal data the service does not
  need to record.
- **Alerts:** alert on user-visible harm — errors rising, latency
  breaching what was promised, a service down — not on every
  warning. An alert that fires daily gets ignored; an ignored
  alert is the same as no alert. Every alert names who acts on it
  and what the first step is.
