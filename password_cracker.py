from flask import Flask, render_template_string
import hashlib, time, itertools, random, string

app = Flask(__name__)

# Load all passwords from the wordlist
def load_wordlist(filename=None):
    # Default: wordlist.txt in the same directory as this file
    if filename is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        filename = os.path.join(base_dir, 'wordlist.txt')

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            passwords = [line.strip() for line in f if line.strip()]
        print(f"Loaded {len(passwords)} passwords from: {filename}")
        return passwords
    except FileNotFoundError:
        print(f"Error: {filename} not found. CWD: {os.getcwd()}")
        return []
    except Exception as e:
        print(f"Error loading {filename}: {e}")
        return []

def hash_sha256(password):
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def salted_hash(password):
    salt = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return salt, hashlib.sha256((salt + password).encode('utf-8')).hexdigest()

def brute_force(target_hash, max_length=5): #Change the 5 to match whatever letter limit you want (Higher means longer wait times)
    chars = string.ascii_lowercase + string.digits
    print(f"Brute-forcing hash: {target_hash[:10]}... with charset: {chars}")
    start = time.time()
    for length in range(1, max_length + 1):
        for guess in itertools.product(chars, repeat=length):
            attempt = ''.join(guess)
            if hash_sha256(attempt) == target_hash:
                print(f"Found match: {attempt}")
                return attempt, round(time.time() - start, 6)
    print(f"No match found for hash {target_hash[:10]}...")
    return "Not found", round(time.time() - start, 6)

@app.route("/")
def index():
    print("\nProcessing wordlist...\n")
    passwords = load_wordlist()
    if not passwords:
        return "<h1>Error: Wordlist is empty, not found, or failed to load</h1>"
    
    results = []
    print(f"Processing {len(passwords)} passwords...")
    for i, pwd in enumerate(passwords, 1):
        print(f"\nProcessing password {i}: '{pwd}' (length: {len(pwd)})")
        result = {'password': pwd}

        # SHA256
        start = time.time()
        sha_hash = hash_sha256(pwd)
        sha_time = round(time.time() - start, 6)
        print(f"SHA-256 hash: {sha_hash[:10]}..., Time: {sha_time}s")

        # Salted SHA256
        start = time.time()
        salt, salted = salted_hash(pwd)
        salted_time = round(time.time() - start, 6)
        print(f"Salted hash: {salted[:10]}..., Salt: {salt}, Time: {salted_time}s")

        # Dictionary attack
        start = time.time()
        dict_found = any(hash_sha256(p) == sha_hash for p in passwords)
        dict_time = round(time.time() - start, 6)
        print(f"Dictionary attack result: {'Found' if dict_found else 'Not Found'}, Time: {dict_time}s")

        # Brute-force for passwords <= 5 characters
        if len(pwd) <= 5: #change the 5 to whatever letter limit you desire though the higher the longer it will take
            print(f"Attempting brute-force for '{pwd}' (hash: {sha_hash[:10]}...)")
            brute_result, brute_time = brute_force(sha_hash)
            print(f"Brute-force result: {brute_result}, Time: {brute_time}s")
        else:
            brute_result, brute_time = "Skipped (too long)", "-"
            print(f"Brute-force skipped (password length: {len(pwd)} > 5)")

        # Add all to result
        result.update({
            'sha_hash': sha_hash,
            'sha_time': sha_time,
            'salt': salt,
            'salted_hash': salted,
            'salted_time': salted_time,
            'dict_result': "Found" if dict_found else "Not Found",
            'dict_time': dict_time,
            'brute_result': brute_result,
            'brute_time': brute_time
        })

        results.append(result)
    
    print(f"\nTotal passwords processed: {len(results)}")
    return render_template_string(TEMPLATE, results=results)

import os  # Added for os.getcwd()

TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Password Cracker Report</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f6f6f6;
            padding: 30px;
        }
        h1 {
            text-align: center;
            color: #222;
        }
        table {
            margin: auto;
            border-collapse: collapse;
            width: 95%;
            background: #fff;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
        th, td {
            border: 1px solid #ccc;
            padding: 10px;
            font-size: 14px;
            text-align: center;
        }
        th {
            background: #333;
            color: white;
        }
        tr:nth-child(even) {
            background: #f0f0f0;
        }
        code {
            font-size: 12px;
            color: #b30000;
        }
    </style>
</head>
<body>
    <h1>Password Cracker Report</h1>
    <table>
        <tr>
            <th>Password</th>
            <th>SHA-256 Hash</th>
            <th>SHA Time (s)</th>
            <th>Salt</th>
            <th>Salted Hash</th>
            <th>Salted Time (s)</th>
            <th>Dict Result</th>
            <th>Dict Time (s)</th>
            <th>Brute Force Result</th>
            <th>Brute Time (s)</th>
        </tr>
        {% for r in results %}
        <tr>
            <td>{{ r.password }}</td>
            <td><code>{{ r.sha_hash }}</code></td>
            <td>{{ r.sha_time }}</td>
            <td>{{ r.salt }}</td>
            <td><code>{{ r.salted_hash }}</code></td>
            <td>{{ r.salted_time }}</td>
            <td>{{ r.dict_result }}</td>
            <td>{{ r.dict_time }}</td>
            <td>{{ r.brute_result }}</td>
            <td>{{ r.brute_time }}</td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
"""

if __name__ == "__main__":
    app.run(debug=True)