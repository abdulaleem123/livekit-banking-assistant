from __future__ import annotations
from typing import Optional, Dict, Tuple
import hashlib, random, time

from db_driver import DatabaseDriver, Customer
from prompts import POLICIES, FIRST_TIME_TIPS


class BankingService:
    """
    Pure business-logic service for the Banking onboarding flow.
    - Customer lookup/create
    - Email OTP issue/verify (demo, in-memory with expiry)
    - Password policy + hashing (demo SHA-256; use bcrypt/argon2 in prod)
    - Preferences update
    - First-time tips & policy explainers
    """

    OTP_TTL_SECONDS = 5 * 60  # 5 minutes

    def __init__(self) -> None:
        self.db = DatabaseDriver()
        # email -> {"code": "123456", "exp": 1234567890}
        self._otp_store: Dict[str, Dict[str, int | str]] = {}

    # -------------------------
    # Customers
    # -------------------------
    def find_customer(
        self,
        cnic: Optional[str] = None,
        email: Optional[str] = None,
        phone: Optional[str] = None,
    ) -> Optional[Customer]:
        if email:
            email = email.strip().lower()
        return self.db.find_customer(cnic=cnic, email=email, phone=phone)

    def create_customer(self, full_name: str, email: str, phone: str, cnic: str) -> Customer:
        email = email.strip().lower()
        return self.db.create_customer(full_name, email, phone, cnic)

    # -------------------------
    # OTP / Email Verification
    # -------------------------
    def issue_email_otp(self, email: str) -> None:
        """
        Generates a 6-digit OTP and stores it in-memory with expiry.
        In production: send via SES/SendGrid and store server-side only.
        """
        email = email.strip().lower()
        code = f"{random.randint(100000, 999999)}"
        self._otp_store[email] = {"code": code, "exp": int(time.time()) + self.OTP_TTL_SECONDS}

    def verify_email_otp(self, email: str, code: str) -> bool:
        email = email.strip().lower()
        rec = self._otp_store.get(email)
        if not rec:
            return False
        if int(time.time()) > int(rec["exp"]):
            # expired
            del self._otp_store[email]
            return False
        if code.strip() != rec["code"]:
            return False
        # success -> consume
        del self._otp_store[email]
        return True

    def mark_email_verified(self, customer_id: int) -> None:
        self.db.mark_email_verified(customer_id)

    # -------------------------
    # Passwords
    # -------------------------
    @staticmethod
    def _hash_password(pw: str) -> str:
        """
        Demo hashing. Replace with bcrypt/argon2id in production.
        """
        return hashlib.sha256(pw.encode("utf-8")).hexdigest()

    @staticmethod
    def password_policy_check(pw: str) -> Optional[str]:
        """
        Policy: >=12 chars, at least 1 lower, 1 upper, 1 digit, 1 symbol.
        Returns None if OK, else an error message.
        """
        if len(pw) < 12:
            return "Password must be at least 12 characters."
        if not any(c.islower() for c in pw):
            return "Include at least one lowercase letter."
        if not any(c.isupper() for c in pw):
            return "Include at least one uppercase letter."
        if not any(c.isdigit() for c in pw):
            return "Include at least one digit."
        if not any(not c.isalnum() for c in pw):
            return "Include at least one symbol."
        return None

    def set_password(self, customer_id: int, password: str) -> Tuple[bool, str]:
        err = self.password_policy_check(password)
        if err:
            return False, err
        self.db.set_password_hash(customer_id, self._hash_password(password))
        return True, "Password set successfully."

    # -------------------------
    # Preferences
    # -------------------------
    def set_preferences(
        self,
        customer_id: int,
        alerts_enabled: Optional[bool] = None,
        statement_delivery: Optional[str] = None,  # 'email' | 'paper' | 'both'
        language: Optional[str] = None,            # e.g., 'en', 'ur'
    ) -> Dict:
        return self.db.set_preferences(
            customer_id,
            alerts_enabled=alerts_enabled,
            statement_delivery=statement_delivery,
            language=language,
        )

    # -------------------------
    # Tips / Policies
    # -------------------------
    @staticmethod
    def first_time_tips() -> str:
        return FIRST_TIME_TIPS

    @staticmethod
    def explain_policy(topic: str) -> str:
        t = topic.lower().strip()
        if t not in POLICIES:
            return "Unknown policy. Try: refund, cancellation, warranty, privacy, tos."
        return POLICIES[t]
