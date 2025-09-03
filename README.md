# Password Cracker

This project is a simple **Flask web application** that demonstrates different password cracking techniques, including:

- **SHA-256 hashing**
- **Salted SHA-256 hashing**
- **Dictionary attacks**
- **Brute-force attacks** (limited to configurable max length)

The app reads passwords from a **wordlist file** and generates a web-based report showing the results.

---

## Features

- For each password in the wordlist, the app will:
- Generate its SHA-256 hash and measure time taken.
- Generate a salted SHA-256 hash.
- Attempt a dictionary attack against the SHA-256 hash.
- Attempt a brute-force attack (if the password length ≤ 5 by default).
- The results are displayed in a clean HTML table.

---

## Configuration

- Brute force length: By default set to ≤ 5. You can change this in:
```bash
def brute_force(target_hash, max_length=5):
```
- Wordlist location: The script auto-loads wordlist.txt from the same folder. You can change the path in load_wordlist() if needed.

---

## Example Output

When running with a small wordlist, the web report will look like this:
```sql
+----------+------------------------------------------+-----------+----------+------------------------------------------+-------------+-------------+-------------+-------------------+--------------+
| Password | SHA-256 Hash                             | SHA Time  | Salt     | Salted Hash                              | Salted Time | Dict Result | Dict Time   | Brute Force Result | Brute Time   |
+----------+------------------------------------------+-----------+----------+------------------------------------------+-------------+-------------+-------------+-------------------+--------------+
| 1234     | 03ac674216f3e15c761ee1a5e255f067953623c8 | 0.0s      | kZ8GfA7L | 7d83917c4ffb8e07fdd0d9d4f4d871f2cf0f7c82 | 0.0s        | Found       | 0.0s        | 1234              | 0.124s       |
| ...      | ...                                      | ...       | ...      | ...                                      | ...         | ...         | ...         | ...               | ...          |
```

---