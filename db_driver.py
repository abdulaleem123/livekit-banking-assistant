# D:\medical\call\db_driver.py
import sqlite3
from typing import Optional
from dataclasses import dataclass
from contextlib import contextmanager

@dataclass
class Customer:
    id: int
    full_name: str
    email: str
    phone: str
    cnic: str
    email_verified: bool = False
    password_hash: Optional[str] = None
    alerts_enabled: bool = True
    statement_delivery: str = "email"  # email|paper|both
    language: str = "en"

class DatabaseDriver:
    def __init__(self, db_path: str = "banking_db.sqlite"):
        self.db_path = db_path
        self._init_db()

    @contextmanager
    def _get_connection(self):
        conn = sqlite3.connect(self.db_path)
        try:
            yield conn
        finally:
            conn.close()

    def _init_db(self):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            
            # Create customers table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS customers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    full_name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    phone TEXT NOT NULL,
                    cnic TEXT UNIQUE NOT NULL,
                    email_verified INTEGER DEFAULT 0,
                    password_hash TEXT,
                    alerts_enabled INTEGER DEFAULT 1,
                    statement_delivery TEXT DEFAULT 'email',
                    language TEXT DEFAULT 'en',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.commit()

    def create_customer(self, full_name: str, email: str, phone: str, cnic: str) -> Customer:
        """Create a new customer"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(
                    """INSERT INTO customers (full_name, email, phone, cnic) 
                       VALUES (?, ?, ?, ?)""",
                    (full_name, email, phone, cnic)
                )
                conn.commit()
                customer_id = cursor.lastrowid
                
                return Customer(
                    id=customer_id,
                    full_name=full_name,
                    email=email,
                    phone=phone,
                    cnic=cnic,
                    email_verified=False
                )
            except sqlite3.IntegrityError as e:
                if "email" in str(e):
                    raise Exception("Email already exists")
                elif "cnic" in str(e):
                    raise Exception("CNIC already exists")
                else:
                    raise Exception("Customer creation failed")

    def find_customer(self, cnic: Optional[str] = None, email: Optional[str] = None, phone: Optional[str] = None) -> Optional[Customer]:
        """Find a customer by CNIC, email, or phone"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            
            if cnic:
                cursor.execute("SELECT * FROM customers WHERE cnic = ?", (cnic,))
            elif email:
                cursor.execute("SELECT * FROM customers WHERE email = ?", (email,))
            elif phone:
                cursor.execute("SELECT * FROM customers WHERE phone = ?", (phone,))
            else:
                return None
                
            row = cursor.fetchone()
            if not row:
                return None
            
            return Customer(
                id=row[0],
                full_name=row[1],
                email=row[2],
                phone=row[3],
                cnic=row[4],
                email_verified=bool(row[5]),
                password_hash=row[6],
                alerts_enabled=bool(row[7]),
                statement_delivery=row[8],
                language=row[9]
            )

    def mark_email_verified(self, customer_id: int) -> bool:
        """Mark customer's email as verified"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE customers SET email_verified = 1 WHERE id = ?",
                (customer_id,)
            )
            conn.commit()
            return cursor.rowcount > 0

    def set_password_hash(self, customer_id: int, password_hash: str) -> bool:
        """Set password hash for customer"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE customers SET password_hash = ? WHERE id = ?",
                (password_hash, customer_id)
            )
            conn.commit()
            return cursor.rowcount > 0

    def set_preferences(self, customer_id: int, alerts_enabled: Optional[bool] = None, 
                       statement_delivery: Optional[str] = None, language: Optional[str] = None) -> dict:
        """Update customer preferences"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            
            updates = []
            params = []
            
            if alerts_enabled is not None:
                updates.append("alerts_enabled = ?")
                params.append(int(alerts_enabled))
            
            if statement_delivery is not None:
                updates.append("statement_delivery = ?")
                params.append(statement_delivery)
                
            if language is not None:
                updates.append("language = ?")
                params.append(language)
            
            if updates:
                params.append(customer_id)
                query = f"UPDATE customers SET {', '.join(updates)} WHERE id = ?"
                cursor.execute(query, params)
                conn.commit()
            
            # Return current preferences
            cursor.execute(
                "SELECT alerts_enabled, statement_delivery, language FROM customers WHERE id = ?",
                (customer_id,)
            )
            row = cursor.fetchone()
            if row:
                return {
                    "alerts_enabled": bool(row[0]),
                    "statement_delivery": row[1],
                    "language": row[2]
                }
            return {}

    def get_all_customers(self) -> list[Customer]:
        """Get all customers (for testing/admin purposes)"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM customers")
            rows = cursor.fetchall()
            
            return [
                Customer(
                    id=row[0],
                    full_name=row[1],
                    email=row[2],
                    phone=row[3],
                    cnic=row[4],
                    email_verified=bool(row[5]),
                    password_hash=row[6],
                    alerts_enabled=bool(row[7]),
                    statement_delivery=row[8],
                    language=row[9]
                )
                for row in rows
            ]