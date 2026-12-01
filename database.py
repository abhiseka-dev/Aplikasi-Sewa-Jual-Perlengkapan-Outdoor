import mysql.connector


def konek():
  return mysql.connector.connect(
      host="localhost",
      user="root",
      password="",
      database="uas_pbo",  # ganti sesuai nama DB di phpMyAdmin
  )


if __name__ == "__main__":
  try:
    db = konek()
    print("Berhasil konek ke database!")
    db.close()
  except Exception as e:
    print("Gagal konek:", e)