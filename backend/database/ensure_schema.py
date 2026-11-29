"""Create / upgrade the tables used by checkout, payments, profit tracking and reviews.

Runs once at server start (see app.py). Every step is idempotent and guarded,
so it is safe on a database that already has data.
"""

import MySQLdb.cursors


def _column_exists(cursor, table, column):
    cursor.execute(
        """
        SELECT COUNT(*) AS c FROM information_schema.COLUMNS
        WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = %s AND COLUMN_NAME = %s
        """,
        (table, column),
    )
    row = cursor.fetchone()
    return bool(row["c"] if isinstance(row, dict) else row[0])


def _table_exists(cursor, table):
    cursor.execute(
        """
        SELECT COUNT(*) AS c FROM information_schema.TABLES
        WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = %s
        """,
        (table,),
    )
    row = cursor.fetchone()
    return bool(row["c"] if isinstance(row, dict) else row[0])


def _add_column(cursor, table, column, ddl):
    if _table_exists(cursor, table) and not _column_exists(cursor, table, column):
        cursor.execute(f"ALTER TABLE `{table}` ADD COLUMN `{column}` {ddl}")
        print(f"[schema] added {table}.{column}")


def ensure_schema(app):
    from database.db import mysql

    with app.app_context():
        try:
            conn = mysql.connection
            cursor = conn.cursor(MySQLdb.cursors.DictCursor)
        except Exception as error:
            print("[schema] WARNING - database not reachable, skipped upgrade:", error)
            return
        try:
            # ---------------- products: cost price (for profit) ----------------
            _add_column(cursor, "products", "cost_price", "DECIMAL(10,2) NULL DEFAULT NULL")

            # ---------------- orders ----------------
            _add_column(cursor, "orders", "cod_charge", "DECIMAL(10,2) NOT NULL DEFAULT 0")
            _add_column(cursor, "orders", "unit_cost", "DECIMAL(10,2) NULL DEFAULT NULL")
            _add_column(cursor, "orders", "transaction_id", "VARCHAR(64) NULL DEFAULT NULL")
            _add_column(cursor, "orders", "checkout_id", "VARCHAR(40) NULL DEFAULT NULL")
            _add_column(cursor, "orders", "paid_at", "DATETIME NULL DEFAULT NULL")

            # ---------------- payments ledger ----------------
            if not _table_exists(cursor, "payments"):
                cursor.execute(
                    """
                    CREATE TABLE payments (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        user_id INT NULL,
                        order_id INT NULL,
                        amount DECIMAL(10,2) NOT NULL DEFAULT 0,
                        payment_method VARCHAR(40) NULL,
                        payment_status VARCHAR(40) NULL,
                        payment_date TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP
                    )
                    """
                )
                print("[schema] created payments")
            _add_column(cursor, "payments", "order_id", "INT NULL DEFAULT NULL")
            _add_column(cursor, "payments", "transaction_id", "VARCHAR(64) NULL DEFAULT NULL")
            _add_column(cursor, "payments", "card_last4", "VARCHAR(4) NULL DEFAULT NULL")
            _add_column(cursor, "payments", "cod_charge", "DECIMAL(10,2) NOT NULL DEFAULT 0")
            _add_column(cursor, "payments", "profit", "DECIMAL(10,2) NULL DEFAULT NULL")

            # ---------------- reviews ----------------
            if not _table_exists(cursor, "reviews"):
                cursor.execute(
                    """
                    CREATE TABLE reviews (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        user_id INT NOT NULL,
                        product_id INT NOT NULL,
                        order_id INT NULL,
                        rating TINYINT NOT NULL,
                        review TEXT NULL,
                        created_at TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
                        INDEX idx_reviews_product (product_id),
                        INDEX idx_reviews_user (user_id)
                    )
                    """
                )
                print("[schema] created reviews")
            _add_column(cursor, "reviews", "order_id", "INT NULL DEFAULT NULL")
            _add_column(cursor, "reviews", "created_at", "TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP")

            conn.commit()
        except Exception as error:  # never block server start-up
            conn.rollback()
            print("[schema] WARNING - could not upgrade schema:", error)
        finally:
            cursor.close()
