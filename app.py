
    
import json
import random
import string
from pathlib import Path

import streamlit as st


# ----------------------------- Backend -----------------------------
class BankBackend:
    """Stores account data in data.json using the existing account format."""

    def __init__(self, path="data.json"):
        self.path = Path(path)
        self.data = []

        if self.path.exists():
            try:
                with self.path.open("r", encoding="utf-8") as fs:
                    loaded = json.load(fs)
                if isinstance(loaded, list):
                    self.data = loaded
                else:
                    st.error("data.json must contain a list of accounts.")
            except (json.JSONDecodeError, OSError) as err:
                st.error(f"Could not read {self.path}: {err}")

    def save(self):
        with self.path.open("w", encoding="utf-8") as fs:
            json.dump(self.data, fs, indent=4)

    @staticmethod
    def generate_accountno():
        digits = random.choices(string.digits, k=3)
        alpha = random.choices(string.ascii_letters, k=2)
        special = random.choices("!@#$%^&*()", k=2)
        chars = digits + alpha + special
        random.shuffle(chars)
        return "".join(chars)

    def find(self, account_no, pin):
        for acc in self.data:
            if str(acc.get("accountNo.")) == str(account_no).strip() and str(acc.get("pin")) == str(pin).strip():
                return acc
        return None


# ----------------------------- Streamlit UI -----------------------------
st.set_page_config(page_title="Bank Management System", page_icon="🏦", layout="centered")
st.title("🏦 Bank Management System")
st.caption("Create and manage bank accounts")

bank = BankBackend()


def show_account_details(acc):
    safe_details = dict(acc)
    safe_details["pin"] = "****"
    st.json(safe_details)


create_tab, deposit_tab, withdraw_tab, details_tab, update_tab, delete_tab = st.tabs(
    ["Create", "Deposit", "Withdraw", "Details", "Update", "Delete"]
)


# ----------------------------- Create Account -----------------------------
with create_tab:
    st.subheader("Create New Account")

    with st.form("create_account_form"):
        name = st.text_input("Name")
        age = st.number_input("Age", min_value=0, max_value=120, step=1)
        contact = st.text_input("Contact")
        email = st.text_input("Email")
        pin = st.text_input("4-digit PIN", type="password", max_chars=4)
        create_clicked = st.form_submit_button("Create Account")

    if create_clicked:
        name = name.strip()
        contact = contact.strip()
        email = email.strip()

        if not name or "@" not in email:
            st.error("Enter a valid name and email.")
        elif age < 18:
            st.error("Account cannot be created: age must be 18 or above.")
        elif not contact.isdigit():
            st.error("Contact must contain numbers only.")
        elif not pin.isdigit() or len(pin) != 4:
            st.error("PIN must contain exactly 4 digits.")
        else:
            account = {
                "name": name,
                "age": int(age),
                "contact": contact,