# Threat modeling

Before checking anything, answer in writing:

- **What are we protecting?** User accounts, money, personal data,
  the ability to keep running.
- **From whom?** An anonymous visitor, a logged-in user attacking
  another user, a malicious input, a stolen credential, a
  compromised dependency.
- **What is the worst realistic outcome?** Money moved, data read,
  accounts taken over, the service stopped.
- **Where does untrusted data enter?** Every request field, file
  upload, URL, header, and message from another service is
  untrusted until validated.

The threat model decides where to look hardest. A system with no
payments needs less attention on money movement and more on data
exposure; a system with file uploads needs attention on what is
uploaded and where it is stored.
