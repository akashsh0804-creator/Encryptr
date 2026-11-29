# Encryptr

### Secure Text and File Encryption Application

Encryptr is a Python-based encryption application designed to protect
sensitive text and documents using established cryptographic algorithms.
It combines modern authenticated encryption, password-based key
derivation, and MySQL-powered operation history within a user-friendly
graphical interface.

The project aims to provide a practical introduction to cryptography
while demonstrating how secure encryption techniques can be implemented
in a real-world application.

------------------------------------------------------------------------

## 🔐 Overview

Encryptr provides encryption and decryption functionality for both text
and files, allowing users to secure sensitive information through
multiple cryptographic algorithms.

With support for modern encryption standards such as AES-256-GCM and
ChaCha20-Poly1305, Encryptr prioritizes data confidentiality, integrity,
and secure password-based encryption.

The application also incorporates MySQL database integration to maintain
a history of encryption and decryption operations without storing
sensitive information.

## ✨ Features

### 1. Multiple Encryption Algorithms

Encryptr supports several cryptographic algorithms for different
encryption requirements.

**Text Encryption** - DES - Triple DES (3DES) - AES - ChaCha20

**File Encryption** - AES-256-GCM - ChaCha20-Poly1305

Modern authenticated encryption algorithms are used for file encryption
to provide both confidentiality and integrity verification.

### 2. File Encryption and Decryption

Encryptr supports encrypting and decrypting documents and other files
without modifying their original contents.

**Supported file formats:** - TXT (`.txt`) - Microsoft Word (`.docx`) -
PDF (`.pdf`) - Other file types through the **All Files** option.

**Key capabilities:** - Encrypt files into a versioned `.enc`
container. - Decrypt encrypted files using the original password. -
Preserve the exact original file bytes during encryption and
decryption. - Detect unauthorized modifications through authenticated
encryption. - Automatically identify the encryption algorithm and
required metadata from the encrypted container.

Files are processed as raw binary data. No document parsing, conversion,
or content modification takes place.

### 3. Secure Password-Based Encryption

File encryption uses password-based key derivation rather than storing
raw encryption keys.

**Security implementation:** - PBKDF2-HMAC-SHA256 for key derivation. -
200,000 PBKDF2 iterations. - 16-byte cryptographic salt. - 12-byte
nonce. - AES-256-GCM and ChaCha20-Poly1305 authenticated encryption.

Each encrypted file contains the metadata required for decryption,
allowing the application to identify the encryption algorithm and
reconstruct the encryption key from the user's password.

### 4. MySQL Database Integration

Encryptr integrates MySQL to maintain a record of encryption and
decryption activities.

**Recorded information:** - Operation type (Encryption/Decryption). -
File name or `TEXT INPUT` identifier. - Encryption algorithm. -
Operation status. - Input size. - Output size. - Operation timestamp.

**Privacy and security:**

The database stores operation metadata only. Passwords, encryption keys,
plaintext, and file contents are never stored in the history database.

### 5. File History and Operation Tracking

A dedicated **File History** screen allows users to review previous
encryption and decryption operations.

The history system provides visibility into past operations, including
their algorithms, filenames, timestamps, processing status, and file
sizes.

Both text and file operations can be recorded in MySQL.

### 6. Graphical User Interface

Encryptr provides a graphical interface built with CustomTkinter.

**Interface features:** - Dedicated text encryption screens. - File
Encryption screen. - File History screen. - Navigation menu for
accessing application features. - Simple encryption and decryption
workflows.

Existing text encryption functionality is retained alongside the new
file encryption features.

------------------------------------------------------------------------

## 🛠️ Technology Stack

  Technology           Purpose
  -------------------- ------------------------------------------------
  Python               Core application development
  CustomTkinter        Graphical user interface
  Cryptography         Cryptographic algorithms and secure encryption
  MySQL                Encryption and decryption history
  PBKDF2-HMAC-SHA256   Password-based key derivation

## 🔒 File Encryption Architecture

Encryptr uses a versioned `.enc` container format to store encrypted
file data and the metadata required for decryption.

**Container structure:** - Magic identifier. - Format version. -
Algorithm identifier. - KDF iteration count. - 16-byte salt. - 12-byte
nonce. - Authenticated ciphertext.

The container header is also used as Additional Authenticated Data
(AAD). This ensures that unauthorized modifications to the header are
detected during decryption.

**Supported file encryption algorithms:**

#### AES-256-GCM

-   Uses a 256-bit encryption key.
-   Provides authenticated encryption.
-   Detects ciphertext and metadata tampering.

#### ChaCha20-Poly1305

-   Uses a 256-bit encryption key.
-   Provides authenticated encryption.
-   Offers an alternative to AES-based encryption.

Both algorithms require the original password for successful decryption.

## 🗄️ Database Configuration

MySQL is used to store operation history.

The database server must be running, and the required schema must be
created before history recording and retrieval can work.

The application uses the following environment variables:

-   `ENCRYPTR_DB_HOST`
-   `ENCRYPTR_DB_PORT`
-   `ENCRYPTR_DB_USER`
-   `ENCRYPTR_DB_PASSWORD`
-   `ENCRYPTR_DB_NAME`

Database credentials should be configured through operating-system
environment variables rather than hardcoded into the application.

If MySQL is unavailable, file encryption and decryption can still
operate. However, the application will report that the corresponding
history entry could not be saved.

------------------------------------------------------------------------

## 🚀 Installation and Setup

### Prerequisites

-   Python 3.x
-   MySQL Server
-   MySQL Workbench (optional, for database management)

### Step 1: Install Dependencies

Clone or download the project and navigate to the Encryptr directory.

Install the required Python packages:

``` bash
pip install -r requirements.txt
```

### Step 2: Configure the Database

Open MySQL Workbench or the MySQL command-line interface.

Execute the following SQL file:

``` text
database/schema.sql
```

This creates the database structure required for operation history.

### Step 3: Configure Environment Variables

Copy the values provided in `.env.example` into your operating-system
environment variables.

Replace the example database credentials with your actual MySQL
configuration.

**Note:** The application does not automatically load `.env` files.

### Step 4: Run the Application

Navigate to the Encryptr project directory and execute:

``` bash
python main.py
```

------------------------------------------------------------------------

## 📌 Important Implementation Notes

-   File encryption processes data as raw bytes, preserving the original
    file contents.
-   DOCX is supported as the modern Microsoft Word document format.
-   Legacy DOC files can also be selected through the **All Files**
    option and are preserved byte-for-byte.
-   File encryption supports other file types as well, even though TXT,
    DOCX, and PDF are highlighted in the file chooser.
-   DES and 3DES remain available in the existing text encryption
    interface but are not offered for file encryption.
-   File encryption currently reads the complete file into memory. Very
    large files may require significant memory resources.
-   A streaming authenticated encryption format is a potential future
    improvement.

## 🎯 Project Objectives

Encryptr was developed with the following objectives:

1.  Understand the principles and practical implementation of
    cryptography.
2.  Explore widely adopted encryption algorithms and their applications.
3.  Implement secure password-based encryption and decryption.
4.  Develop a practical application for protecting sensitive text and
    documents.
5.  Integrate database functionality for tracking encryption operations.
6.  Provide an intuitive graphical interface for interacting with
    cryptographic functionality.
7.  Demonstrate the importance of data confidentiality, integrity, and
    secure key management.

## 🔮 Future Improvements

Potential enhancements for future versions include:

-   Additional encryption algorithms and cryptographic techniques.
-   RSA-based asymmetric encryption and secure key exchange.
-   Hashing and digital signature functionality.
-   Secure key management and storage.
-   Streaming encryption for large files.
-   File integrity verification tools.
-   Encryption performance benchmarks.
-   Automated unit and integration testing.
-   Improved database management and history filtering.
-   Cross-platform application packaging for Windows, macOS, and Linux.

## 🤝 Contributions

Contributions, suggestions, and bug reports are welcome.

Developers interested in cryptography, Python application development,
and information security are encouraged to explore the project and
suggest improvements.

------------------------------------------------------------------------

**Encryptr --- Protecting information through secure and reliable
encryption.**
