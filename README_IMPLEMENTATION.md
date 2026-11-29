# Encryptr: MySQL history and document-file encryption

## What's added

- New **File Encryption** screen in the existing navigation menu.
- New **File History** screen.
- TXT, DOCX and PDF files are encrypted as raw bytes. No parsing or conversion is
  performed, so decrypting restores the exact original file bytes.
- AES-256-GCM and ChaCha20-Poly1305 authenticated encryption.
- A versioned `.enc` container that identifies its algorithm and carries the
  salt and nonce needed for decryption.
- PBKDF2-HMAC-SHA256 password derivation (200,000 iterations).
- MySQL text and file operation history: operation, file name (or TEXT INPUT), algorithm, status, input/output
  sizes and timestamp. Passwords, keys, plaintext and file contents are never
  written to MySQL.
- Existing DES, 3DES, AES and ChaCha20 text screens are retained.

## Setup

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Create the database and table. In MySQL Workbench or the MySQL command line,
   run `database/schema.sql`.

3. Set database environment variables. Copy `.env.example` values into your
   operating-system environment, replacing the password:

   - `ENCRYPTR_DB_HOST`
   - `ENCRYPTR_DB_PORT`
   - `ENCRYPTR_DB_USER`
   - `ENCRYPTR_DB_PASSWORD`
   - `ENCRYPTR_DB_NAME`

   The application does not load `.env` files automatically.

4. Start the application from the `Encryptr` project directory:

   ```bash
   python main.py
   ```

## File encryption format

The `.enc` container has a fixed header containing the magic identifier,
format version, algorithm identifier, KDF iteration count, 16-byte salt and
12-byte nonce, followed by authenticated ciphertext. The header is also used
as AEAD associated data, so metadata tampering is detected.

AES uses AES-256-GCM. ChaCha20 uses ChaCha20-Poly1305. Both use a password
rather than saving a raw key to disk. The same password is required to decrypt.

## Notes

- The MySQL server must be running and the schema must exist for history to be
  recorded or displayed. File encryption itself still runs if MySQL is
  unavailable; the screen reports that history could not be saved.
- File encryption supports any file as bytes; the chooser highlights TXT,
  DOCX, PDF and `.enc`, but users can choose other files via "All files".
- DOCX is the modern Word format. Legacy binary `.doc` is not explicitly
  highlighted but can be selected using "All files" and will also be preserved
  byte-for-byte.
- DES and 3DES remain in the existing text-only UI and are not offered for
  file encryption.
- This initial implementation reads the complete file into memory. For very
  large files, a streaming authenticated file format would be a future upgrade.
