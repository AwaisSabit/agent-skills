# Data protection

- Personal data is collected only where the system needs it, and
  the system says why.
- Personal data is encrypted in transit and at rest where the
  project requires it, and the encryption used is a standard
  algorithm, not a home-made one.
- Backups hold the same protection as the live data. A backup with
  no protection is a copy of the data left outside.
- Data is deleted when it is no longer needed, and deletion removes
  it from backups within the project's stated window.
- Error messages, API responses, and logs do not return personal
  data the caller does not need.
- Insecure crypto: weak or home-made encryption, hard-coded keys,
  predictable random values where randomness matters, or passwords
  stored without a proper hashing algorithm.
