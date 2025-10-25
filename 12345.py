import psycopg2

class DB_connecter:
    def __init__(self, dbname, user, password, host='localhost', port=5432):
        """PostgreSQL bilan ulanish"""
        try:
            self.connection = psycopg2.connect(
                dbname=dbname,
                user=user,
                password=password,
                host=host,
                port=port
            )
            self.cursor = self.connection.cursor()
            print("✅ PostgreSQL bazasiga muvaffaqiyatli ulandik.")
        except Exception as e:
            print("❌ Ulanishda xatolik:", e)
            self.connection = None
            self.cursor = None

    def add_user(self, name, phone, address, age):
        """Yangi foydalanuvchi qo‘shish"""
        if self.cursor is None:
            print("❌ Cursor mavjud emas.")
            return
        try:
            query = """
                INSERT INTO users (name, phone_number, address, age)
                VALUES (%s, %s, %s, %s);
            """
            self.cursor.execute(query, (name, phone, address, age))
            self.connection.commit()
            print("✅ Foydalanuvchi qo‘shildi!")
        except Exception as e:
            print("⚠️ Xatolik:", e)

    def show_users(self):
        """Barcha foydalanuvchilarni ko‘rsatish"""
        if self.cursor is None:
            print("❌ Cursor mavjud emas.")
            return
        try:
            self.cursor.execute("SELECT * FROM users ORDER BY id;")
            rows = self.cursor.fetchall()
            if not rows:
                print("📭 Jadval bo‘sh.")
            else:
                print("\n📋 Foydalanuvchilar ro‘yxati:")
                for row in rows:
                    print(f"ID: {row[0]} | Name: {row[1]} | Phone: {row[2]} | Address: {row[3]} | Age: {row[4]}")
                print("----------------------------")
        except Exception as e:
            print("⚠️ Xatolik:", e)

    def update_user(self, user_id, new_name, new_phone, new_address, new_age):
        """Foydalanuvchi ma’lumotlarini yangilash"""
        if self.cursor is None:
            print("❌ Cursor mavjud emas.")
            return
        try:
            query = """
                UPDATE users
                SET name = %s, phone_number = %s, address = %s, age = %s
                WHERE id = %s;
            """
            self.cursor.execute(query, (new_name, new_phone, new_address, new_age, user_id))
            self.connection.commit()
            if self.cursor.rowcount > 0:
                print("♻️ Ma’lumot yangilandi!")
            else:
                print("❌ Bunday ID topilmadi.")
        except Exception as e:
            print("⚠️ Xatolik:", e)

    def delete_user(self, user_id):
        """Foydalanuvchini o‘chirish"""
        if self.cursor is None:
            print("❌ Cursor mavjud emas.")
            return
        try:
            query = "DELETE FROM users WHERE id = %s;"
            self.cursor.execute(query, (user_id,))
            self.connection.commit()
            if self.cursor.rowcount > 0:
                print("🗑️ Foydalanuvchi o‘chirildi!")
            else:
                print("❌ Bunday ID topilmadi.")
        except Exception as e:
            print("⚠️ Xatolik:", e)

    def close_connection(self):
        """Ulanishni yopish"""
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()
        print("🔒 Ulanish yopildi.")


# === Asosiy boshqaruv funksiyasi ===
def Manager_users():
    connecter = DB_connecter(
        dbname="n71_baza",
        user="n71_admin",
        password="123",
        host='localhost',
        port=5432
    )

    while True:
        print("\n========= MENYU =========")
        print("1. Foydalanuvchi qo‘shish")
        print("2. Foydalanuvchilarni ko‘rish")
        print("3. Ma’lumotni yangilash")
        print("4. Foydalanuvchini o‘chirish")
        print("5. Chiqish")
        print("==========================")

        tanlov = input("Tanlov (1–5): ")

        if tanlov == "1":
            name = input("Ism: ")
            phone = input("Telefon raqami: ")
            address = input("Manzil: ")
            age = int(input("Yosh: "))
            connecter.add_user(name, phone, address, age)

        elif tanlov == "2":
            connecter.show_users()

        elif tanlov == "3":
            user_id = int(input("Yangilanishi kerak bo‘lgan foydalanuvchi ID: "))
            new_name = input("Yangi ism: ")
            new_phone = input("Yangi telefon raqami: ")
            new_address = input("Yangi manzil: ")
            new_age = int(input("Yangi yosh: "))
            connecter.update_user(user_id, new_name, new_phone, new_address, new_age)

        elif tanlov == "4":
            user_id = int(input("O‘chiriladigan foydalanuvchi ID: "))
            connecter.delete_user(user_id)

        elif tanlov == "5":
            connecter.close_connection()
            print("👋 Dastur tugatildi.")
            break

        else:
            print("❌ Noto‘g‘ri tanlov. Qayta urinib ko‘ring.")

if __name__ == "__main__":
    Manager_users()