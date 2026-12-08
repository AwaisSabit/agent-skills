# Deployment strategies

- **Rolling deploy:** replace instances a few at a time. Simple,
  and the service stays up. A bad release affects a fraction of
  traffic before it is noticed.
- **Blue-green:** run the new version beside the old one, switch
  traffic over, keep the old one ready. Fast rollback, but it
  costs double the capacity during the switch.
- **Canary:** send a small share of traffic to the new version
  first, watch it, then widen. Best for risky changes; needs
  traffic splitting and good metrics.
- **Recreate:** stop the old version, start the new one. Only
  acceptable where brief downtime is fine.

Pick the simplest strategy that the risk allows. A canary for a
typo fix is wasted effort; a recreate deploy for a payment service
is a risk nobody agreed to. Record which strategy was chosen and
why.
