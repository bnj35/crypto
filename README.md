# Ancient Cryptography Decoder 🏛️

A school engineering project focused on implementing and solving classical cryptography puzzles, specifically RSA encryption and Caesar cipher variants.

## 📋 Project Overview

This project contains implementations of cryptographic algorithms used to solve "ancient scroll" puzzles:

- **RSA Cipher**: Complete implementation with key generation, encryption, and decryption
- **Caesar Cipher**: Specialized for numeric data with coordinate parsing
- **Interactive Tools**: Command-line interfaces for solving custom puzzles

### 🎯 Educational Objectives

- Understanding RSA cryptography fundamentals
- Implementation of mathematical algorithms (GCD, modular arithmetic)
- Practical application of encryption/decryption techniques
- Docker containerization for development environments

## 🚀 Getting Started

### Prerequisites

- Docker and Docker Compose
- Python 3.11+ (if running locally)

### Quick Start with Docker

1. Clone the repository:
```bash
git clone <repository-url>
cd crypto
```

2. Start the Jupyter Lab environment:
```bash
docker-compose up
```

3. Access Jupyter Lab at `http://localhost:8888`

### Local Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Install the package in development mode:
```bash
cd app
pip install -e .[dev]
```

## 📁 Project Structure

```
crypto/
├── app/
│   ├── __init__.py
│   ├── message.py          # RSA encryption/decryption implementation
│   ├── gps.py             # Caesar cipher and coordinate parsing
│   ├── pyproject.toml     # Package configuration
│   └── .ipynb_checkpoints/
├── docker-compose.yml     # Docker service configuration
├── Dockerfile            # Container definition
├── requirements.txt      # Python dependencies
└── .gitignore           # Git ignore rules
```

## 🔧 Core Components

### RSA Implementation ([`message.py`](app/message.py))

- **[`RSAMath`](app/message.py)**: Mathematical utilities for RSA operations
  - GCD and Extended Euclidean Algorithm
  - Modular inverse calculation
  - Prime number testing and factorization
  - Efficient modular exponentiation

- **[`RSACipher`](app/message.py)**: Complete RSA cipher implementation
  - Automatic private key derivation from public key
  - Message encryption/decryption
  - Detailed step-by-step output for educational purposes

### Caesar Cipher Implementation ([`gps.py`](app/gps.py))

- **[`CaesarCipher`](app/gps.py)**: Numeric Caesar cipher for coordinate decryption
- **[`CoordinateParser`](app/gps.py)**: GPS coordinate formatting and parsing

## 🎮 Usage Examples

### Solving Alexander's Message

```python
from message import solve_alexander_message

# Decrypt the ancient message
message = solve_alexander_message()
```

### Solving the GPS Puzzle

```python
from gps import solve_ancient_puzzle

# Decrypt coordinates from the ancient scroll
decrypted, coordinates = solve_ancient_puzzle()
```

### Custom RSA Operations

```python
from message import RSACipher

# Create RSA cipher with public key
rsa = RSACipher(n=3233, e=17)

# Encrypt a message
encrypted = rsa.encrypt_message("HELLO")

# Decrypt cipher numbers
decrypted = rsa.decrypt_message([1234, 5678, 9012])
```

## 🧪 Running the Code

### In Docker Container

1. Start the container:
```bash
docker-compose up
```

2. Create a new notebook or run Python files directly in Jupyter Lab

### Command Line Execution

```bash
# Run Alexander's message solver
python app/message.py

# Run GPS coordinate solver
python app/gps.py
```

## 🔍 Algorithms Implemented

### RSA Cryptography
- **Key Generation**: Prime factorization and Euler's totient function
- **Encryption**: `c = m^e mod n`
- **Decryption**: `m = c^d mod n`
- **Key Recovery**: Private key derivation from public parameters

### Caesar Cipher (Numeric)
- **Decryption**: Reverse shift of numeric characters
- **Coordinate Parsing**: GPS coordinate format recognition

## 📚 Mathematical Concepts

- **Modular Arithmetic**: Core foundation for RSA operations
- **Prime Numbers**: Factorization and primality testing
- **Extended Euclidean Algorithm**: For modular inverse calculation
- **Binary Exponentiation**: Efficient power computation

## 🐳 Docker Configuration

The project uses Docker for consistent development environments:

- **Base Image**: Python 3.11-slim
- **Services**: Jupyter Lab server
- **Ports**: 8888 (Jupyter Lab interface)
- **Volumes**: Live code mounting for development

## 🎓 Educational Notes

This project demonstrates:

1. **Cryptographic Implementation**: Real-world application of mathematical concepts
2. **Algorithm Efficiency**: Optimized implementations for educational clarity
3. **Interactive Learning**: Step-by-step output for understanding RSA operations
4. **Practical Application**: Solving puzzle-based scenarios

