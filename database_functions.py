import mysql.connector
from database import con, cursor
import session

class DatabaseFunctions:

    # ==========================
    # LOAD ALL PRODUCTS
    # ==========================

    @staticmethod
    def get_all_products():

        cursor.execute("""

            SELECT
            id,
            category,
            product_name,
            `condition`,
            price,
            stock_count,
            created_by,
            image_path

            FROM product

            ORDER BY category, product_name

        """)

        return cursor.fetchall()


    # ==========================
    # LOAD CATEGORY
    # ==========================

    @staticmethod
    def get_products_by_category(category):

        cursor.execute("""

            SELECT
                id,
                category,
                product_name,
                `condition`,
                price,
                stock_count,
                created_by

            FROM product

            WHERE category=%s

            ORDER BY product_name

        """,(category,))

        return cursor.fetchall()


    # ==========================
    # SEARCH PRODUCT
    # ==========================

    @staticmethod
    def get_products_by_category(category):

        cursor.execute("""

            SELECT
                id,
                category,
                product_name,
                `condition`,
                price,
                stock_count,
                created_by,
                image_path

            FROM product

            WHERE category=%s

            ORDER BY product_name

        """, (category,))

        return cursor.fetchall()
    
    # ==========================
    # ADD PRODUCT
    # ==========================

    @staticmethod
    def add_product(category,
                    product_name,
                    condition,
                    price,
                    stock_count,
                    created_by,
                    image_path=""):

        cursor.execute("""

            INSERT INTO product(

                category,
                product_name,
                `condition`,
                price,
                stock_count,
                created_by,
                image_path

            )

            VALUES(

                %s,%s,%s,%s,%s,%s,%s

            )

        """,(category,
             product_name,
             condition,
             price,
             stock_count,
             created_by,
             image_path))

        con.commit()

        return cursor.lastrowid


    # ==========================
    # UPDATE PRODUCT
    # ==========================

    @staticmethod
    def update_product(product_id,
                       category,
                       product_name,
                       condition,
                       price,
                       stock_count,
                       created_by,
                       image_path=""):

        cursor.execute("""

            UPDATE product

            SET

                category=%s,

                product_name=%s,

                `condition`=%s,

                price=%s,

                stock_count=%s,

                created_by=%s,

                image_path=%s

            WHERE id=%s

        """,(category,
             product_name,
             condition,
             price,
             stock_count,
             created_by,
             image_path,    
             product_id))

        con.commit()

        return cursor.rowcount    
    
    @staticmethod
    def update_stock(product_id, stock):

        cursor.execute(

            """
            UPDATE product
            SET stock_count=%s
            WHERE id=%s
            """,

            (stock, product_id)

        )

        con.commit()
    
        # ==========================
    # DELETE PRODUCT
    # ==========================

    @staticmethod
    def delete_product(product_id):

        cursor.execute("""

            DELETE FROM product

            WHERE id=%s

        """,(product_id,))

        con.commit()

        return cursor.rowcount


    # ==========================
    # GET PRODUCT BY ID
    # ==========================

    @staticmethod
    def get_product_by_id(product_id):

        cursor.execute("""

            SELECT
                id,
                category,
                product_name,
                `condition`,
                price,
                stock_count,
                created_by,
                image_path

            FROM product

            WHERE id=%s

        """,(product_id,))

        return cursor.fetchone()


    # ==========================
    # DASHBOARD COUNTS
    # ==========================

    @staticmethod
    def get_dashboard_counts():

        cursor.execute("SELECT COUNT(*) FROM product")
        total_products = cursor.fetchone()[0]

        cursor.execute("SELECT IFNULL(SUM(stock_count),0) FROM product")
        total_stock = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM product WHERE stock_count<=5"
        )
        low_stock = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM product WHERE stock_count=0"
        )
        out_of_stock = cursor.fetchone()[0]

        return (
            total_products,
            total_stock,
            low_stock,
            out_of_stock
        )

    @staticmethod
    def update_stock(product_id, stock):

        cursor.execute(

            """
            UPDATE product
            SET stock_count=%s
            WHERE id=%s
            """,

            (stock, product_id)

        )

        con.commit()


    @staticmethod
    def get_product_by_id(product_id):

        cursor.execute(

            """
            SELECT *
            FROM product
            WHERE id=%s
            """,

            (product_id,)

        )

        return cursor.fetchone()

    @staticmethod
    def search_product(keyword):

        cursor.execute("""

            SELECT
                id,
                category,
                product_name,
                `condition`,
                price,
                stock_count,
                created_by,
                image_path

            FROM product

            WHERE
                category LIKE %s
                OR product_name LIKE %s

            ORDER BY category, product_name

        """, (
            f"%{keyword}%",
            f"%{keyword}%"
        ))

        return cursor.fetchall()


    
    @staticmethod
    def get_all_users():

        cursor.execute(

            """

            SELECT

            id,

            full_name,

            username,

            role,

            status

            FROM users

            ORDER BY id

            """

        )

        return cursor.fetchall()
    

    @staticmethod
    def add_user(
        full_name,
        username,
        password,
        role,
        status
    ):

        cursor.execute(

            """
            INSERT INTO users
            (
            full_name,
            username,
            password,
            role,
            status
            )

            VALUES
            (%s,%s,%s,%s,%s)
            """,

            (
                full_name,
                username,
                password,
                role,
                status
            )

        )

        con.commit()


    # ==========================
    # LOAD RECENT ACTIVITIES
    # ==========================

    @staticmethod
    def get_recent_activities(limit=100):

        cursor.execute("""
            SELECT
                created_at,
                username,
                activity
            FROM activity_log
            ORDER BY id DESC
            LIMIT %s
        """, (limit,))

        return cursor.fetchall()
    
    @staticmethod
    def get_user_by_id(user_id):

        cursor.execute(

            """

            SELECT

            *

            FROM users

            WHERE id=%s

            """,

            (user_id,)

        )

        return cursor.fetchone()

    @staticmethod
    def update_user(

        user_id,

        full_name,

        username,

        password,

        role,

        status

    ):

        cursor.execute(

            """

            UPDATE users

            SET

            full_name=%s,

            username=%s,

            password=%s,

            role=%s,

            status=%s

            WHERE id=%s

            """,

            (

                full_name,

                username,

                password,

                role,

                status,

                user_id

            )

        )

        con.commit()


    @staticmethod
    def get_user_status(user_id):

        cursor.execute(
        "SELECT status FROM users WHERE id=%s",
        (user_id,)
        )

        row = cursor.fetchone()

        return row[0]

    def update_user_status(user_id, status):

        cursor.execute(

            "UPDATE users SET status=%s WHERE id=%s",

            (status, user_id)

        )

        con.commit()

    
    @staticmethod
    def delete_user(user_id):

        cursor.execute(

            """
            DELETE FROM users
            WHERE id=%s
            """,

            (user_id,)

        )

        con.commit()


    @staticmethod
    def get_out_of_stock_products():

        cursor.execute("""
            SELECT
                id,
                category,
                product_name,
                `condition`,
                price,
                stock_count,
                created_by,
                image_path
            FROM product
            WHERE stock_count = 0
            ORDER BY product_name
        """)

        return cursor.fetchall()

    @staticmethod
    def log_activity(username, activity):

        cursor.execute(
            """
            INSERT INTO activity_log
            (username, activity)
            VALUES
            (%s, %s)
            """,
            (username, activity)
        )

        con.commit()