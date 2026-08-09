# KeystoreInspector

Reads SHA-1 / SHA-256 / MD5 fingerprints + validity from a Java keystore via keytool —
the values for Firebase / Google Sign-In / Play App Signing. Stdlib only.

The password is **never** passed on the command line (visible to `ps`). It comes from the
`KEYSTORE_PASSWORD` env var or a secure prompt, piped to keytool over stdin. The debug
keystore uses its public password automatically.

```bash
python3 keystore_inspector.py --debug                        # ~/.android/debug.keystore
KEYSTORE_PASSWORD=… python3 keystore_inspector.py app.jks --alias upload
python3 keystore_inspector.py app.jks --alias upload         # prompts securely
```
