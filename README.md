# ATM Simulation System (Python) 🏧

This is a simple yet logical Banking System simulation built using Python. The project focuses on real-world scenarios like secure PIN entry and balance maintenance using **Custom Exceptions**.

## ✨ Features
- **PIN Authentication:** Users must enter a hardcoded PIN to access their account.
- **Minimum Balance Check:** Prevents withdrawals if the remaining balance falls below **1000**. (Uses custom `BalanceExceptionError`).
- **Security Lock:** If a user enters the wrong PIN 3 times, the account is blocked for a specific duration (Uses custom `AttemptExceptionError`).
- **Recursion:** Uses recursive function calls to allow users to retry PIN entry.

## 🛠️ Concepts Used
- **Custom Exception Handling:** Implementing specialized error classes for banking logic.
- **Global vs Local Scope:** Managing user attempts across function calls.
- **Time Module:** Simulating real-time account blocking.
- **Input Validation:** Ensuring user data is handled correctly.

## 🚀 How to Run
1. Make sure you have Python installed.
2. Download the `atm_script.py` file.
3. Run the script using:
   ```bash
   python atm_script.py
